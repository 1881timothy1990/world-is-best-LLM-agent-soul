# RUUN v15 Unified

1,098 preserved skill workflows. 54 core skills in `.agents/skills/`, 1,044 additional skills in categorized `library/skills/` folders. No 1,000-entry directory. [Full index](SKILL_INDEX.md).

- `python -S release_check.py` — local QA, routing, runtime and unit tests.
- `python install_ruun.py --scope global` — preview; add `--profile full --apply` for all local skill folders.
- `python -S mcp_server.py` — legacy local stdio MCP.
- [Unified guide](UNIFIED_GUIDE.md) — reviewed knowledge ingestion, bounded local-model workers and dataset preparation.

The library is not model weights. No account memory changes, live model training or unlimited autonomous permissions are claimed. GitHub Actions checks source, not the correctness of every skill.

`PROJECT_KNOWLEDGE.md` preserves the v14 combined text byte-for-byte because all 1,098 skill bodies are unchanged. The v15 index supplies the current paths.
