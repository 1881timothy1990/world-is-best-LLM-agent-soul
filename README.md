# RUUN v14 Automation

1098 skill workflows (1086 preserved, 12 new). Local legacy MCP stdio server with eight bounded read-only tools; cross-platform QA workflow; repeatable release gate. See [MCP_GUIDE.md](MCP_GUIDE.md).

## Verify
`python release_check.py`

## Install
`python install_ruun.py --scope global` previews; add `--profile full --apply` for full local installation. Project mode: `--scope project --project PATH`. Review the source before running. Existing differing files are preserved.

Not a trained model, independent agent runtime or account-memory installation. Live client, CI and hardware results require external verification.
