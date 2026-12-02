# v13 read-only QA runtime
Run `python runtime.py EXAMPLE_QA_TASKS.json --max-parallel 2`. The executor validates the complete DAG using the existing planner, runs independent checks in bounded threads, waits for each wave and blocks descendants of failures. The only registered operations are local catalog validation, synthetic routing benchmarks and evidence-format checking. No network, shell, arbitrary plugin, model or external agent runs. Resource identifiers are logical; this is not a sandbox for hostile Python. Do not add untrusted operations to the registry. Test using `python -m unittest -v test_runtime.py`.


## v14 update
12 automation workflows; local legacy MCP subset, bounded read-only tools, cross-platform CI definition and release gate. See MCP_GUIDE.md. Remote authentication, real client/agent and complete external data import remain separate work.
