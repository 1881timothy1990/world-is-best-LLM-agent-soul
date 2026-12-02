# RUUN v14 local MCP and automation

The dependency-free Python server implements a subset of legacy MCP 2025-11-25 stdio tools, not modern 2026-07-28 stateless HTTP. Eight tools expose catalogue status, routing, exact skill lookup, validation, synthetic benchmark, planning, allowlisted read-only QA and evidence metadata checks. No shell, arbitrary files, external API, secrets or repository writes. Independent client interoperability remains unverified.

## Setup
From a reviewed checkout: `python release_check.py`. Preview installation with `python install_ruun.py --scope global`; full installation with `python install_ruun.py --scope global --profile full --apply`. Register in a supported Codex CLI with `codex mcp add ruun -- python -S /absolute/path/to/ruun/mcp_server.py` (Windows: quote absolute path; use actual Python executable). Check `codex mcp list` and test tool calls. Registration is not performed by copying files. ChatGPT web needs a supported remote connection or desktop integration; the local server is not deployed to ChatGPT.

## GitHub
QA runs on main pushes, PRs, manual dispatch and a weekly schedule, with read-only permissions, pinned actions and three OS runners. It does not automatically merge or install unreviewed upstream updates. For upgrades, review source, license, pinned version, diff and gate, then merge after approval. No secret inputs.

## References
- https://modelcontextprotocol.io/specification/2025-11-25
- https://blog.modelcontextprotocol.io/posts/mcp-roadmap/
- https://developers.openai.com/learn/docs-mcp
- https://docs.github.com/en/actions/reference/security/secure-use
