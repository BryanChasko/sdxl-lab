# sdxl lab

decision: use this repo when you need sdxl rendered with a recorded
seed, a versioned workflow graph, and a sidecar per image, on a local
comfyui host or a short-lived ec2 gpu. sdxl is open weights, so unlike
the hosted labs this one can measure wall seconds and vram itself;
today the inherited record carries vram only (52-70% peak on a
12gb-class card, 4 of 4 presets pass), so per-image local cost stays
null until a first timed run lands here. ec2 dollars in this repo are
computed from the launch log (rate times ran-hours), never billed
totals. there is no bedrock sdxl lane in our records and none is
claimed here.

the lab follows the [ergo](https://github.com/BryanChasko/ergo)
shape: fixture first, ledger rows with unknown as null, `bin/check`
on every change, sidecar or it did not ship.

## the lanes, as recorded

| lane        | checkpoint             | sampler         | steps | cfg | size      | cost basis        |
| ----------- | ---------------------- | --------------- | ----- | --- | --------- | ----------------- |
| local base  | sd_xl_base_1.0         | dpmpp_2m/karras | 20    | 7.0 | 1024x1024 | null (unmeasured) |
| local turbo | DreamShaperXL turbo v2 | euler/normal    | 8     | 2.0 | 1344x768  | null (unmeasured) |
| ec2 spot    | sd_xl_base_1.0 + lora  | euler_ancestral | 28    | 5.5 | per job   | computed, labeled |
| bedrock     | none recorded          |                 |       |     |           | spend usd 0       |

the ec2 record behind the computed lane: g5.xlarge and g5.2xlarge
hosts in us-west-2, 61 launch-log rows dominated by capacity waits,
three priced runs totaling 10.91 instance-hours at about usd 11.45
computed, and 448 images in the project clone. details and conflicts
in [docs/references/official.md](docs/references/official.md) and
[docs/cost-and-usage-projections.md](docs/cost-and-usage-projections.md).

## run the offline check

```bash
python3 -m venv .venv && .venv/bin/pip install pytest ruff
bin/check
python3 -m sdxl_lab ec2-examples
```

tests never touch a gpu or the network. live renders are
execute-gated (see [evals/tasks.json](evals/tasks.json)) and a live
ec2 run stops or terminates in the same run it launches.

## layout

| path                        | what it is                                             |
| --------------------------- | ------------------------------------------------------ |
| `sdxl_lab/workflow.py`      | the 8-node graph template; base and turbo presets      |
| `sdxl_lab/runner.py`        | poll/fetch/skip mechanics and the sidecar builder      |
| `sdxl_lab/pricing.py`       | ec2 computed examples; local cost null by construction |
| `evals/tasks.json`          | local fixture, ec2 spot fixture, turbo backlog tracks  |
| `docs/fleet-field-notes.md` | png-chunk provenance, seed discipline, capacity shape  |
| `runs/`                     | run ledgers; unknown is null, never zero               |

## housekeeping

prompts, images, and brand specifics from the private records behind
this lab are not reproduced here. parameter fields, counts, rates,
and failure lessons are; prompt text is new and generic. if a private
record and this repo disagree, this repo's measured rows win once
they exist.
