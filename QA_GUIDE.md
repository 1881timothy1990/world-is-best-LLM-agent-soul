# RUUN v10 quality engineering

## Run offline checks
- `python qa_engine.py validate`: index, paths, basic front matter, SHA-256, graph and route references. SHA-256 detects changes relative to supplied manifest, not authenticity or safety.
- `python qa_engine.py route "Windows 11 tweak regression"`: transparent substring-based suggestion; not semantic or trained routing. Review results.
- `python qa_engine.py benchmark`: synthetic fixtures; no model is invoked. Cases overlap rule terms, so this is a smoke/regression check, not a held-out performance benchmark.
- `python -m unittest -v test_qa.py`: positive/negative tests including tamper detection.
- `python qa_engine.py evidence claims.json`: accepts an array of claim objects with id, status (VERIFIED/INFERENCE/HYPOTHESIS/UNKNOWN), source, locator, checked_at, evidence. Checks fields only; a human or agent must verify source authenticity and entailment.

## Release gate
Record scope, versions, risk, requirement ID, test ID, environment, expected/actual result, status, evidence path, reviewer, defect and rollback. Test unit/integration/E2E plus boundary/negative cases as appropriate. PASS means executed and passed; FAIL, BLOCKED, NOT RUN distinct. No release on unresolved critical risks without authorized exception. For software compare repeatable baseline; for Windows use isolated testing and WPR/WPA, no unsafe tweaks. For science preserve units and uncertainty. For growth validate real events and consent. For agent workflows evaluate tool calls, permissions, output, prompt injection defense and recovery. Do not run downloaded skill code without review.

## External skill intake
Record source URL, license, pinned revision, checksum, dependencies, executable scripts, network/secret access, prompt injection review, test fixtures and rollback before approval. A text checklist is not a security scanner. No external code is fetched or executed by this package.

## Benchmark future real agents
Use unseen representative tasks, frozen environment, repeat runs, a baseline, blind evaluation rubric, failures, cost, latency and confidence intervals. Keep train/test sets separate. The included fixtures are only router regression tests. Individual skill behavior, live Windows, live Codex and live marketing automation require separate tests.


## v12 extension
990 skills (857 preserved, 133 new). Run `python orchestrator.py plan tasks.json` to compute dependency/resource-safe waves; `python -m unittest -v test_orchestrator.py` for planner tests. Planner does not invoke LLMs, apps or external tools.


## v13 extension
1086 skills; 990 unchanged and 96 new. See GAP_AUDIT.md and RUNTIME_GUIDE.md. The executor runs registered read-only local QA checks, not arbitrary agents or commands.


## v14 update
12 automation workflows; local legacy MCP subset, bounded read-only tools, cross-platform CI definition and release gate. See MCP_GUIDE.md. Remote authentication, real client/agent and complete external data import remain separate work.
