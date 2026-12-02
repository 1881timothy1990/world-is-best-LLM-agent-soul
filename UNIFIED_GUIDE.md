# Unified operation

All 1,098 skill contents are preserved. The canonical index maps 54 core skills under `.agents/skills` and 1,044 non-core skills under `library/skills/<category>/`. The installer flattens selected skills into the target host's supported skill folder and copies the categorized reference library separately. The repository layout avoids the GitHub 1,000-entry display limit. Do not commit the flat full-profile installation back into the repository.

## QA and install

Run `python -S release_check.py`. Preview `python install_ruun.py --scope global`; apply with `--apply` or `--profile full --apply`. Conflicting user files are preserved. Register local MCP as described in MCP_GUIDE.md. This is a legacy local stdio implementation, not a deployed remote MCP service.

## Reviewed external knowledge

Use a private, local store outside the repository. `python knowledge_store.py --store PATH refresh` previews the curated URLs; add `--fetch` to fetch candidates. `ingest FILE --source SOURCE --license-note NOTE` snapshots a reviewed local text. `approve SHA256 --reviewer NAME` explicitly records approval only after source, copyright, content and privacy review. `search QUERY` retrieves approved text with provenance. Refresh creates new candidates rather than overwriting approved versions. The tool never trains model weights or executes retrieved text. No universal crawling, external redistribution, or ongoing daemon is enabled.

## Bounded model workers

With a locally installed Ollama service and a reviewed model: `python agent_runner.py "your task" --model MODEL` previews. Add `--execute` for one direct call by default, or `--execute --mode review` for two parallel draft workers and one reviewer, capped at three calls. Per-call payload and guidance budgets are documented in EFFICIENCY_GUIDE.md. Optional `--store PATH` retrieves approved evidence. The service is fixed to loopback and no tools or shell are exposed. Model downloads and a running service are the user's responsibility; use non-sensitive inputs unless local storage/telemetry policy has been verified. Mock tests do not establish live model quality. Outputs are text, not verified external actions.

## Training and memory

`python training_prepare.py TRAIN.jsonl HOLDOUT.jsonl NEW_OUTPUT_DIRECTORY` validates reviewed examples, separates exact normalized prompts and exports chat JSONL. The included two example rows demonstrate the format only. They are not an adequate training corpus or a human approval. Optional `train_local_lora.py --model LOCAL_MODEL --train TRAIN.jsonl --holdout HOLDOUT.jsonl --output NEW_DIR` previews a local LoRA job. Supply reviewed data (at least 10/3 examples), a compatible local safetensors model and an isolated CUDA environment with reviewed, compatible torch/transformers/peft dependencies; add `--execute --license-confirmed` only after review. It runs a bounded adapter training loop and compares held-out loss before/after; live GPU training and library compatibility were NOT RUN. Held-out loss alone is not proof of model quality. No model download or deployment is automatic. The base ChatGPT model and its account memory cannot be modified by this package. Copy MEMORY_PREFERENCE.txt into ChatGPT personalization or project instructions where supported. The reference folder is private and must not be uploaded into a public repository.

## Upstream documentation

- GitHub directory limit: https://docs.github.com/en/rest/repos/contents
- OpenAI skills: https://developers.openai.com/api/docs/guides/tools-skills
- Fine-tuning availability: https://developers.openai.com/api/docs/guides/supervised-fine-tuning (new users no longer eligible as of Dec 2 2026; eligible existing customers until Jan 6 2027, subject to base model shutdown).
- ChatGPT memory: https://help.openai.com/en/articles/8590148-memory-in-chatgpt
