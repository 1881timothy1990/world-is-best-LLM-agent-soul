# RUUN v12 Multidomain

990 skills: 857 preserved and 133 new workflows. Programming languages, platforms, web/social apps, IT, authorized REA, motion design, editing and multi-skill coordination.

## Verify

```sh
python qa_engine.py validate
python qa_engine.py benchmark
python -m unittest -v test_qa.py test_mega.py test_orchestrator.py
python orchestrator.py plan EXAMPLE_TASKS.json
```

## Install

Python 3.9+: `python install_ruun.py --scope global` previews. Add `--profile full --apply` to install the full library. Default core profile is 46 discoverable skills and separate complete library. For project installation use `--scope project --project PATH`. Existing differing files are preserved. See ORCHESTRATION_GUIDE.md.

The planner computes dependency-safe waves using declared logical resources; it does not run agents, modify ChatGPT settings, install REA or train models. Skill workflows are not evidence of professional qualifications. Synthetic test results do not establish general AI accuracy or superiority.
