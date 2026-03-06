# multimodal-agent-memory

A tiny, file-first memory layer for multimodal agents.

## Motivation

Many agent demos keep memory hidden inside framework internals. This repo keeps memory explicit, inspectable, and versionable by storing events in JSONL.

## What it does

- append multimodal events (`text`, `image`, `table`, etc.)
- build a compact context window for next-step prompting
- compute modality-level usage stats

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .

agent-memory --file examples/session_memory.jsonl stats
agent-memory --file examples/session_memory.jsonl context --max-events 5
agent-memory --file examples/session_memory.jsonl add --role user --modality image --content "new screenshot uploaded"
```

## Design notes

- append-only logs for reproducibility
- no external DB dependency
- easy to plug into any MLLM/agent runtime

## Project layout

- `src/multimodal_agent_memory/timeline.py`: event model + memory timeline
- `src/multimodal_agent_memory/cli.py`: CLI tool
- `examples/session_memory.jsonl`: sample chat memory

## Future work

- add memory compaction (rolling summary)
- add privacy filters before persistence
- add semantic retrieval over historical image notes
