# RUUN v16 Efficient

1,098 unchanged skill workflows: 54 core and 1,044 in 94 categorized folders. Search the complete catalogue without loading it into a model. [Skill index](SKILL_INDEX.md).

- `python efficient_search.py "query" --limit 6` — metadata search.
- `python efficient_search.py "query" --limit 4 --budget-bytes 8192` — complete verified selected instructions.
- `python -S release_check.py` — local QA and regression tests.
- `python install_ruun.py --scope global` — dry-run, core by default; add `--apply` to install. Full profile is optional, not recommended for context-limited hosts.
- `python -S mcp_server.py` — local legacy stdio MCP, nine tools.
- [Efficiency guide](EFFICIENCY_GUIDE.md), [baseline comparison](EFFICIENCY_REPORT.json), [unified guide](UNIFIED_GUIDE.md), [MCP guide](MCP_GUIDE.md).

A workflow and tool library, not model weights or an autonomous global installation. Byte and fixture metrics are not proof of actual token savings or model superiority. All private references remain in the private ZIP only.
