#!/usr/bin/env python3
"""Normalize mixed chat exports into one Markdown file per chat.

This script uses only the Python standard library. It supports .md, .markdown,
.txt, .json, and .jsonl inputs. It does not modify originals.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Iterable

SUPPORTED_SUFFIXES = {".md", ".markdown", ".txt", ".json", ".jsonl"}


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "untitled"


def stringify_content(content: Any) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict):
                if "text" in item:
                    parts.append(str(item["text"]))
                elif "content" in item:
                    parts.append(stringify_content(item["content"]))
                else:
                    parts.append(json.dumps(item, ensure_ascii=False))
            else:
                parts.append(str(item))
        return "\n".join(p for p in parts if p)
    if isinstance(content, dict):
        if "text" in content:
            return str(content["text"])
        if "content" in content:
            return stringify_content(content["content"])
        return json.dumps(content, ensure_ascii=False, indent=2)
    return str(content)


def extract_messages(obj: dict[str, Any]) -> list[dict[str, Any]]:
    for key in ("messages", "chat_messages", "conversation", "turns"):
        value = obj.get(key)
        if isinstance(value, list):
            return [m for m in value if isinstance(m, dict)]
    return []


def format_json_chat(obj: dict[str, Any], source: Path, index: int, chat_id: str) -> str:
    title = obj.get("title") or obj.get("name") or obj.get("summary") or f"{source.stem} {index}"
    created = obj.get("created_at") or obj.get("created") or obj.get("start_time")
    updated = obj.get("updated_at") or obj.get("modified_at") or obj.get("end_time")
    messages = extract_messages(obj)

    lines = [
        "---",
        f"chat_id: {chat_id}",
        f"source_path: {source.as_posix()}",
        f"source_title: {str(title).replace(chr(10), ' ')[:200]}",
        f"created_at: {created if created is not None else ''}",
        f"modified_at: {updated if updated is not None else ''}",
        "---",
        "",
        f"# {title}",
        "",
    ]
    if messages:
        for i, message in enumerate(messages, start=1):
            role = message.get("role") or message.get("sender") or message.get("author") or "message"
            content = stringify_content(message.get("content") or message.get("text") or message.get("message"))
            if not content and "parts" in message:
                content = stringify_content(message.get("parts"))
            lines.extend([f"## Message {i}: {role}", "", content.strip(), ""])
    else:
        lines.extend(["```json", json.dumps(obj, ensure_ascii=False, indent=2), "```", ""])
    return "\n".join(lines)


def iter_json_chats(path: Path) -> Iterable[dict[str, Any]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() == ".jsonl":
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            value = json.loads(line)
            if isinstance(value, dict):
                yield value
        return

    value = json.loads(text)
    if isinstance(value, list):
        for item in value:
            if isinstance(item, dict):
                yield item
    elif isinstance(value, dict):
        for key in ("conversations", "chats", "items", "data"):
            nested = value.get(key)
            if isinstance(nested, list):
                for item in nested:
                    if isinstance(item, dict):
                        yield item
                return
        yield value


def normalize_file(path: Path, output_dir: Path, next_number: int) -> int:
    suffix = path.suffix.lower()
    if suffix in {".md", ".markdown", ".txt"}:
        chat_id = f"CHAT-{next_number:06d}"
        title = path.stem
        text = path.read_text(encoding="utf-8", errors="replace")
        out = output_dir / f"{chat_id}-{slugify(title)}.md"
        out.write_text(
            "\n".join([
                "---",
                f"chat_id: {chat_id}",
                f"source_path: {path.as_posix()}",
                f"source_title: {title}",
                "created_at: ",
                "modified_at: ",
                "---",
                "",
                f"# {title}",
                "",
                text,
            ]),
            encoding="utf-8",
        )
        return next_number + 1

    if suffix in {".json", ".jsonl"}:
        for index, obj in enumerate(iter_json_chats(path), start=1):
            chat_id = f"CHAT-{next_number:06d}"
            title = str(obj.get("title") or obj.get("name") or f"{path.stem}-{index}")
            out = output_dir / f"{chat_id}-{slugify(title)}.md"
            out.write_text(format_json_chat(obj, path, index, chat_id), encoding="utf-8")
            next_number += 1
        return next_number

    return next_number


def main() -> int:
    parser = argparse.ArgumentParser(description="Normalize chat exports into per-chat Markdown files.")
    parser.add_argument("source", help="Source file or directory containing chat exports")
    parser.add_argument("--output", default="normalized-chats", help="Output directory")
    args = parser.parse_args()

    source = Path(args.source).expanduser().resolve()
    output_dir = Path(args.output).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    if source.is_file():
        files = [source]
    else:
        files = sorted(p for p in source.rglob("*") if p.is_file() and p.suffix.lower() in SUPPORTED_SUFFIXES)

    next_number = 1
    for path in files:
        next_number = normalize_file(path, output_dir, next_number)

    manifest = {
        "source": source.as_posix(),
        "output": output_dir.as_posix(),
        "chat_count": next_number - 1,
    }
    (output_dir / "normalization-manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
