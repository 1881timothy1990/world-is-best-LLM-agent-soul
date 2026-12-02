# RUUN v13 Coverage Expansion

1086 skills (990 preserved, 96 new). Adds HPC, advanced computing, defensive security, hardware and production, professional operations, health/food/environment, scientific methods, creative workflows, and runtime QA.

## Verify
```sh
python qa_engine.py validate
python qa_engine.py benchmark
python -m unittest -v test_qa.py test_mega.py test_orchestrator.py test_runtime.py
python runtime.py EXAMPLE_QA_TASKS.json
```

## Install
`python install_ruun.py --scope global` previews; add `--profile full --apply` to install all skills. Project mode: `--scope project --project PATH`. Existing differing files are preserved. See RUNTIME_GUIDE.md.

The catalogue is not model training, certification, exhaustive knowledge, or proof of general AI superiority.
