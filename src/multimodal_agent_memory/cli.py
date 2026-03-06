from __future__ import annotations

import argparse
from pathlib import Path

from .timeline import MemoryEvent, MemoryTimeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Manage multimodal agent memory timeline.")
    parser.add_argument("--file", type=Path, default=Path("./examples/session_memory.jsonl"))
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add")
    p_add.add_argument("--role", required=True)
    p_add.add_argument("--content", required=True)
    p_add.add_argument("--modality", default="text")

    p_ctx = sub.add_parser("context")
    p_ctx.add_argument("--max-events", type=int, default=8)

    sub.add_parser("stats")

    args = parser.parse_args()
    timeline = MemoryTimeline(args.file)

    if args.command == "add":
        timeline.append(
            MemoryEvent(role=args.role, content=args.content, modality=args.modality)
        )
        print("event appended")
    elif args.command == "context":
        for row in timeline.build_context(max_events=args.max_events):
            print(f"{row['timestamp']} {row['role']}: {row['content']}")
    elif args.command == "stats":
        print(timeline.summarize_modalities())


if __name__ == "__main__":
    main()
