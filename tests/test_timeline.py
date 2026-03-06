from pathlib import Path

from multimodal_agent_memory.timeline import MemoryEvent, MemoryTimeline


def test_summarize_modalities(tmp_path: Path) -> None:
    path = tmp_path / "events.jsonl"
    timeline = MemoryTimeline(path)
    timeline.append(MemoryEvent(role="user", content="hello", modality="text"))
    timeline.append(MemoryEvent(role="user", content="image", modality="image"))
    stats = timeline.summarize_modalities()
    assert stats["text"] == 1
    assert stats["image"] == 1
