# fleet field notes: sdxl

field lessons with sources. private records paraphrased.

## the png chunk is the actual run, the workflow file is intent

- one recorded direct run: intended workflow said 25 steps, the
  prompt embedded in the output png said 20 ran. provenance reads
  the embedded chunk first; the workflow file records intent.
- rule: sidecars carry the parameters that ran. a lab run whose
  sidecar disagrees with its workflow file is recorded as the
  sidecar says, with the disagreement named.

## seed discipline exists on paper and breaks by default

- house rule: fix the seed, write it next to the output, same seed
  and graph must reproduce the image. the mcp lane defaults the
  seed to random when the caller omits it and does not return it,
  which silently breaks the rule. one roster lane exposes no seed
  at all and is byte-deterministic only from its plate images
  onward.
- rule kept: this lab always passes an explicit seed and writes it
  in the sidecar. random-by-default is treated as a defect.

## spot capacity is the ec2 cost shape

- 40 of 61 launch-log rows are no-launch capacity outcomes across
  three availability zones. three runs that landed total 10.91
  computed instance-hours. spot reclaim deletes the root volume,
  so renders stream off during the run and setup reruns after
  every stop.
- rule kept: spot-first with streaming renders, stop or terminate
  in the same run, and capacity waits recorded as outcomes, not
  hidden.

## runner defects found and fixed in the lab port

- the early backlog runner swallowed history exceptions, silently
  reused existing files, and carried a dead update line before the
  real checkpoint set. the lab runner raises on history errors and
  keeps the skip-existing gate explicit (`should_skip`).

## quality gates that actually ran

- negative-prompt text/letter/watermark suppression in every graph,
  the safe brief (one subject, no text in model, no prominent
  hands, no exact counts), verification at 100% and final size,
  and the identity score bands (8-10 ship, 6-7 edit, at most 5
  regenerate) from the model-limits record. no sdxl-specific
  validator or scorecard ran in the early sdxl dirs; the lab
  fixture gate is the sidecar-plus-seed check until a scorer lands.
