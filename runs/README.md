# run logs

start with the [readme](../README.md). these files are evidence for
its measured figures, not a tutorial.

no runs yet. each run writes a folder under `runs/<run>/` with a
manifest, the workflow json that ran, one sidecar per image, and a
jsonl ledger whose rows carry `ts`, `lane`, `model`, and `cost_usd`.
unknown is null, never zero: local renders record null cost until a
sourced host rate exists, and ec2 rows carry computed-not-billed
figures with the word computed in the row.
