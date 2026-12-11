# status

## 2026-12-13 sdxl lab scaffolded from the deep-research dossier

- deep research first (workflow over five evidence surfaces plus a
  completeness critic): local comfyui presets and runner, the ec2
  launch log and renders, the bounded bedrock negative, and the
  publish-safety flags. this repo is built only from that dossier.
- added `sdxl_lab/` (8-node workflow template with explicit
  parameters, transport-injected runner with the early defects
  fixed, sidecar builder, ec2 computed-cost table), `evals/`
  (local, ec2 spot, and turbo tracks plus a generic fixture),
  `tests/`, `bin/check` with pre-push hook, and docs (references,
  projections, field notes).
- inherited facts carried with labels: local vram 52-70% peak and
  4/4 presets pass (2026-05-06 record); ec2 computed usd 11.45 over
  10.91 instance-hours for the three fully logged runs, never
  billed; 448 clone images; bedrock sdxl spend usd 0, no lane.
- publish safety: no private prompt bodies, images, brand tokens,
  account or instance ids, profile names, or home paths. generic
  fixture prompt only. secrets scan of the new tree is part of
  review.
- owed: first timed local run (closes seconds-per-image null),
  grained host record for the direct lane, backlog job outcomes
  (6 jobs, 0 surviving pngs in the private dir).
- deletions: none.
