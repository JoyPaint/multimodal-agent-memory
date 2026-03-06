from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List
import json


@dataclass
class MemoryEvent:
    role: str
    content: str
    modality: str = "text"
    timestamp: str = ""
    metadata: Dict[str, str] | None = None

    def normalize(self) -> "MemoryEvent":
        if not self.timestamp:
            self.timestamp = datetime.now(timezone.utc).isoformat()
        if self.metadata is None:
            self.metadata = {}
        return self


class MemoryTimeline:
    """Append-only JSONL memory timeline with compact context builder."""

    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("", encoding="utf-8")

    def append(self, event: MemoryEvent) -> None:
        row = json.dumps(asdict(event.normalize()), ensure_ascii=False)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(row + "\n")

    def load(self) -> List[MemoryEvent]:
        events: List[MemoryEvent] = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            events.append(MemoryEvent(**json.loads(line)))
        return events

    def build_context(self, max_events: int = 8) -> List[dict]:
        events = self.load()[-max_events:]
        return [
            {
                "role": e.role,
                "content": f"[{e.modality}] {e.content}",
                "timestamp": e.timestamp,
                "metadata": e.metadata or {},
            }
            for e in events
        ]

    def summarize_modalities(self) -> Dict[str, int]:
        stats: Dict[str, int] = {}
        for e in self.load():
            stats[e.modality] = stats.get(e.modality, 0) + 1
        return stats


def append_many(timeline: MemoryTimeline, events: Iterable[MemoryEvent]) -> None:
    for event in events:
        timeline.append(event)
