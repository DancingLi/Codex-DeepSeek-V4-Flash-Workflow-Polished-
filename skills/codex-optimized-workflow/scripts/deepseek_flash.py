#!/usr/bin/env python3
"""Minimal DeepSeek Chat Completions helper without third-party dependencies."""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any


def read_text_arg(text: str | None, path: str | None) -> str | None:
    if text is not None:
        return text
    if path is not None:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    return None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Call DeepSeek Chat Completions for bounded code-generation tasks."
    )
    parser.add_argument("--system", help="System prompt text.")
    parser.add_argument("--system-file", help="Read system prompt from a file.")
    parser.add_argument("--task", help="User task text.")
    parser.add_argument("--task-file", help="Read user task from a file.")
    parser.add_argument("--temperature", type=float, default=0.3)
    parser.add_argument("--max-tokens", type=int, default=4000)
    parser.add_argument(
        "--thinking",
        choices=("enabled", "disabled"),
        default="disabled",
        help="DeepSeek thinking mode.",
    )
    parser.add_argument(
        "--reasoning-effort",
        default="high",
        help="Reasoning effort to pass through to DeepSeek.",
    )
    parser.add_argument(
        "--json-out",
        action="store_true",
        help="Print the full JSON response instead of only the assistant content.",
    )
    parser.add_argument(
        "--show-reasoning",
        action="store_true",
        help="Include reasoning_content before content when present.",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        print("DEEPSEEK_API_KEY is not set.", file=sys.stderr)
        return 2

    system_text = read_text_arg(args.system, args.system_file)
    task_text = read_text_arg(args.task, args.task_file)
    if not task_text:
        print("A task is required via --task or --task-file.", file=sys.stderr)
        return 2

    base_url = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/")
    model = os.environ.get("DEEPSEEK_MODEL", "deepseek-v4-flash")

    messages: list[dict[str, str]] = []
    if system_text:
        messages.append({"role": "system", "content": system_text})
    messages.append({"role": "user", "content": task_text})

    payload: dict[str, Any] = {
        "model": model,
        "messages": messages,
        "temperature": args.temperature,
        "max_tokens": args.max_tokens,
        "stream": False,
        "thinking": {"type": args.thinking},
    }

    # DeepSeek rejects reasoning_effort when thinking mode is disabled.
    if args.thinking == "enabled":
        payload["reasoning_effort"] = args.reasoning_effort

    request = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request) as response:
            raw = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"HTTP {exc.code}: {body}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Network error: {exc}", file=sys.stderr)
        return 1

    data = json.loads(raw)
    if args.json_out:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    try:
        message = data["choices"][0]["message"]
    except (KeyError, IndexError, TypeError):
        print(json.dumps(data, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1

    chunks: list[str] = []
    reasoning = message.get("reasoning_content")
    if args.show_reasoning and reasoning:
        chunks.append(reasoning.strip())
    content = message.get("content")
    if isinstance(content, list):
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                text = item.get("text")
                if text:
                    chunks.append(text.strip())
    elif isinstance(content, str):
        chunks.append(content.strip())

    print("\n\n".join(part for part in chunks if part))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
