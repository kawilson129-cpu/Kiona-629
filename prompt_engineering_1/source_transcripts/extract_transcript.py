"""Extract the visible saved conversation without loading its scripts or attachments."""

import ast
from collections import Counter
import csv
from dataclasses import dataclass, field
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import warnings


COURSE = Path(__file__).resolve().parent.parent
OUTPUT = COURSE / "source_transcripts"
HTML = COURSE / "Stay Data Stay Algorithm.html"
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
BLOCKS = set("p div h1 h2 h3 h4 h5 h6 li ul ol blockquote table tr section".split())
SKIP = set("script style button svg form template input".split())
LEXICAL = re.compile(r"[\w]+|[^\w\s]", re.UNICODE)


@dataclass
class Element:
    tag: str
    attrs: dict = field(default_factory=dict)
    content: list = field(default_factory=list)

    def walk(self):
        yield self
        for child in self.content:
            if isinstance(child, Element):
                yield from child.walk()


class SavedPage(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Element("document")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Element(tag, dict(attrs))
        self.stack[-1].content.append(node)
        if tag not in VOID:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].content.append(Element(tag, dict(attrs)))

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        self.stack[-1].content.append(data)


def visible_text(node, preserve_space=False):
    if isinstance(node, str):
        return node if preserve_space else re.sub(r"[\t\r\n ]+", " ", node)
    attrs = node.attrs
    if (
        node.tag in SKIP
        or attrs.get("data-markdown-copy") == "exclude"
        or attrs.get("aria-hidden") == "true"
        or "sr-only" in attrs.get("class", "").split()
    ):
        return ""
    if node.tag == "br":
        return "\n"
    if node.tag == "hr":
        return "\n\n"
    code = "data-code-block-source" in attrs
    if node.tag in {"ol", "ul"} and not preserve_space:
        items = [child for child in node.content if isinstance(child, Element) and child.tag == "li"]
        start = int(attrs.get("start", "1"))
        lines = []
        for index, item in enumerate(items, start):
            marker = f"{index}. " if node.tag == "ol" else "- "
            rendered = visible_text(item).strip().replace("\n", "\n  ")
            lines.append(marker + rendered)
        return "\n" + "\n".join(lines) + "\n"
    text = "".join(visible_text(child, preserve_space or code) for child in node.content)
    if code:
        return "\n\n" + text + "\n\n"
    if preserve_space:
        return text
    if node.tag in {"td", "th"}:
        return text + "  "
    if node.tag in BLOCKS:
        separator = "\n" if node.tag in {"li", "tr"} else "\n\n"
        return text.rstrip() + separator if text.strip() else ""
    return text


def redact(text, secrets):
    for secret in secrets:
        text = re.sub(r"(?<!\w)" + re.escape(secret) + r"(?!\w)", "[REDACTED]", text)
    text = re.sub(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b", "[REDACTED EMAIL]", text)
    text = re.sub(r"https?://(?:chatgpt\.com/\S+|github\.com/[^/\s]+/[^\s]+)", "[REDACTED LINK]", text)
    return text


def message_units(nodes):
    for node in nodes:
        unit = node.attrs.get("data-chatgpt-search-unit-key", "")
        match = re.fullmatch(r"fallback-turn-(\d+):(\d+):(user|assistant)", unit)
        if not match:
            continue
        turn, segment, role = match.groups()
        items = list(node.walk())
        if role == "user":
            roots = [item for item in items if "data-user-message-bubble" in item.attrs]
            chunks = [visible_text(item, preserve_space=True).strip() for item in roots]
        else:
            roots = [item for item in items if item.attrs.get("data-markdown-text-style") == "assistant-message"]
            chunks = [visible_text(item).strip() for item in roots]
        conversation = next((item.attrs["data-chatgpt-selection-conversation-id"] for item in items
                             if "data-chatgpt-selection-conversation-id" in item.attrs), None)
        message_id = node.attrs.get("data-chatgpt-search-message-ids")
        images = [item for item in items if item.tag == "img"]
        text = "\n\n".join(chunk for chunk in chunks if chunk)
        yield turn, segment, role, text, images, conversation, message_id


def tokenizer():
    try:
        import tiktoken
    except ImportError:
        return "Python re lexical tokenizer (model-token proxy)", lambda text: len(LEXICAL.findall(text))
    try:
        encoding = tiktoken.get_encoding("cl100k_base")
    except (OSError, ValueError):
        return "Python re lexical tokenizer (model-token proxy)", lambda text: len(LEXICAL.findall(text))
    return "tiktoken cl100k_base (reference encoding)", lambda text: len(encoding.encode_ordinary(text))


def main():
    page = SavedPage()
    page.feed(HTML.read_text(encoding="utf-8"))
    page.close()
    nodes = list(page.root.walk())
    secrets = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SyntaxWarning)
        source = ast.parse((COURSE / "stay_data_stay.py").read_text(encoding="utf-8-sig"))
    for node in ast.walk(source):
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant):
            if any(isinstance(target, ast.Name) and target.id in {"correct_username", "correct_password"} for target in node.targets):
                if isinstance(node.value.value, str) and node.value.value:
                    secrets.append(node.value.value)

    messages = []
    seen = set()
    pending = []
    conversation_labels = {}
    for turn, segment, role, original, images, conversation, message_id in message_units(nodes):
        if not original and not images:
            continue
        if message_id and message_id in seen:
            continue
        if message_id:
            seen.add(message_id)
        record = (turn, segment, role, redact(original, secrets), images)
        if role == "user":
            pending.append(record)
            continue
        label = conversation_labels.setdefault(conversation, len(conversation_labels) + 1)
        # Excerpt 1 turns 5–6 transition to an unspecified next assignment.
        # Keep original unit numbers in the manifest without treating them as project evidence.
        messages.extend((label, *item) for item in [*pending, record])
        pending.clear()
    messages.extend((0, *item) for item in pending)
    if not messages or not any(role == "assistant" for _, _, _, role, _, _ in messages):
        raise ValueError("No visible conversation extracted.")

    method, count = tokenizer()
    dates = [node.attrs["datetime"] for node in nodes if node.tag == "time" and "datetime" in node.attrs]
    heading = [
        "# Stay Data Stay Algorithm · cleaned historical transcript",
        "",
        "Source: [saved HTML](../Stay%20Data%20Stay%20Algorithm.html), added to Git on 2026-11-28 (b80cbf8).",
        "Visible date marker(s) in the HTML: " + (", ".join(dates) or "none") + ".",
        "The saved page combines separate conversation excerpts. Groups and messages follow saved-page order, preserving the sequence within each group. Cross-group chronology and individual timestamps are unavailable.",
        "Message wording is preserved apart from marked redactions. HTML formatting is represented as plain text, with code indentation retained. Bracketed attachment notes are editorial.",
        "M05–M08 are omitted because they transition to an unspecified next assignment. Message numbers are kept stable for comparison with the original page.",
        "",
    ]
    totals = Counter()
    rows = []
    retained = Counter()
    previous_label = None
    for number, (label, turn, segment, role, text, images) in enumerate(messages, start=1):
        if label == 1 and turn in {"5", "6"}:
            continue
        retained[role] += 1
        if previous_label != label:
            heading.extend([f"## Conversation excerpt {label}", ""])
            previous_label = label
        name = "Student" if role == "user" else "Assistant"
        heading.extend([f'<a id="m{number:02}"></a>', f"### M{number:02} · {name}", ""])
        if images:
            heading.extend([f"[{len(images)} user attachment reference(s); image bytes unavailable in this save.]", ""])
        if text:
            longest = max((len(match.group()) for match in re.finditer(r"`+", text)), default=0)
            fence = "`" * max(3, longest + 1)
            heading.extend([fence + "text", text, fence, ""])
        count_body = re.sub(r"(?m)^(?:  )*(?:- |\d+\. )", "", text)
        tokens = count(re.sub(r"\[REDACTED[^\]]*\]", "", count_body))
        totals[role] += tokens
        rows.append((f"M{number:02}", role, label, turn, segment, len(images), len(text), tokens))

    (OUTPUT / "Stay_Data_Stay_Algorithm.md").write_text("\n".join(heading), encoding="utf-8")
    with (OUTPUT / "message_counts.csv").open("w", encoding="utf-8", newline="") as result:
        writer = csv.writer(result)
        writer.writerow(("message", "role", "excerpt", "html_turn", "html_segment", "attachment_refs", "text_characters", "counted_tokens"))
        writer.writerows(rows)
    summary = {
        "method": method,
        "messages": dict(retained),
        "omitted_messages": ["M05", "M06", "M07", "M08"],
        "token_counts": dict(totals),
        "total_tokens": sum(totals.values()),
        "visible_date_markers": dates,
    }
    (OUTPUT / "extraction_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(method)
    print("Messages:", summary["messages"])
    print("Tokens:", dict(totals), "total:", sum(totals.values()))
    print("Date markers:", dates)
    for number, (label, _, _, role, text, images) in enumerate(messages, start=1):
        print(f"M{number:02} group={label} {role} chars={len(text)} images={len(images)}")
    print("Image types by HTML reference:", dict(Counter(
        "unavailable user blob" if node.attrs.get("src", "").startswith("blob:") else
        "local profile thumbnail" if node.attrs.get("src", "").endswith("/kw.png") else
        "other"
        for node in nodes if node.tag == "img"
    )))


if __name__ == "__main__":
    main()
