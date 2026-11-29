"""Print user messages from Claude Code session transcripts that look like corrections, each with the reply before it."""

import argparse
import glob
import json
import os
import re

CORRECTION_PATTERN = re.compile(
    r"\b(no|don't|dont|stop|again|i said|i told|instead|not what|wrong|you keep|always|never|"
    r"too long|shorter|simpler|unnecessary|didn't ask|remove|revert|undo|why did|why do you|"
    r"misleading|don't (fully )?(get|understand)|use markdown)\b",
    re.IGNORECASE,
)


def message_text(record):
    content = record.get("message", {}).get("content")
    if isinstance(content, str):
        return content.strip()
    return " ".join(
        part.get("text", "") for part in content or [] if isinstance(part, dict) and part.get("type") == "text"
    ).strip()


def is_typed_by_user(record, text):
    return (
        record.get("type") == "user"
        and not record.get("isMeta")
        and text
        and not text.startswith("<")
        and "Base directory for this skill" not in text
        and not text.startswith("[Request interrupted")
    )


def previous_reply(records, index):
    for record in reversed(records[:index]):
        if record.get("type") != "assistant":
            continue
        if record.get("isApiErrorMessage"):
            return "[API error]"
        text = message_text(record)
        if text:
            return text
    return ""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--since", help="only sessions with messages on or after this date (YYYY-MM-DD)")
    parser.add_argument("--exclude", action="append", default=[], help="session ID prefix to skip (e.g. the current one)")
    parser.add_argument("--pattern", help="regex to match instead of the default correction pattern")
    parser.add_argument("--max-length", type=int, default=400, help="skip longer user messages, which are usually new tasks")
    parser.add_argument("--reply-chars", type=int, default=300, help="characters of the previous reply to show")
    arguments = parser.parse_args()

    pattern = re.compile(arguments.pattern, re.IGNORECASE) if arguments.pattern else CORRECTION_PATTERN
    transcript_paths = sorted(glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl")))

    for path in transcript_paths:
        session_id = os.path.basename(path)[:8]
        if any(session_id.startswith(prefix[:8]) for prefix in arguments.exclude):
            continue
        project = os.path.basename(os.path.dirname(path))
        with open(path) as transcript:
            records = [json.loads(line) for line in transcript if line.strip()]

        for index, record in enumerate(records):
            text = message_text(record)
            if not is_typed_by_user(record, text) or len(text) > arguments.max_length:
                continue
            date = record.get("timestamp", "")[:10]
            if arguments.since and date < arguments.since:
                continue
            if not pattern.search(text):
                continue
            reply = previous_reply(records, index).replace("\n", " ")[: arguments.reply_chars]
            print(f"## {project} {session_id} {date}")
            print(f"USER: {text}")
            print(f"BEFORE: {reply}")
            print()


if __name__ == "__main__":
    main()
