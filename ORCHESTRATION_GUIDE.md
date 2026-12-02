# RUUN v12 multi-skill planning

`python orchestrator.py select "C# Rust Android After Effects Premiere Pro"` selects relevant modules. `python orchestrator.py plan EXAMPLE_TASKS.json --max-parallel 4` outputs parallel waves. Tasks declare known skill IDs, dependencies, logical read/write resources and an approval flag for writes. This flag is a declaration, not actual authorization. The host must enforce permissions, canonicalize resources and execute tasks separately. No LLM calls, shell execution or external installation are performed by the planner. All 990 modules are available for selection, not loaded simultaneously.

Test with `python -m unittest -v test_qa.py test_mega.py test_orchestrator.py`. Review source and dependency risks before connecting external REA tooling. For software and media, validate actual target platform/tool versions; mark unavailable targets NOT RUN.


## v13 extension
1086 skills; 990 unchanged and 96 new. See GAP_AUDIT.md and RUNTIME_GUIDE.md. The executor runs registered read-only local QA checks, not arbitrary agents or commands.


## v14 update
12 automation workflows; local legacy MCP subset, bounded read-only tools, cross-platform CI definition and release gate. See MCP_GUIDE.md. Remote authentication, real client/agent and complete external data import remain separate work.
