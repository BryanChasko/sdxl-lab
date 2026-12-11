# official sources: sdxl history in local records

one section per source. private working records are paraphrased;
prompt bodies, brand marks, account and instance ids, and private
paths from those records are not reproduced here.

## local comfyui lane (records, paraphrased)

- the txt2img graph is 8 nodes (checkpoint 1, sampler 3, decode 4,
  latent 5, clip text 6/7, save 8). base preset: sd_xl_base_1.0,
  dpmpp_2m/karras, steps 20, cfg 7.0, 1024x1024. one direct run is
  recorded with seed 101; its intended workflow said 25 steps and
  the png-embedded prompt said 20 actually ran. both numbers are
  kept in `sdxl_lab/workflow.py` history notes.
- the turbo backlog lane overrode the checkpoint to a DreamShaperXL
  turbo build at euler/normal, steps 8, cfg 2.0, 1344x768, seeds
  101..606 across 6 jobs. no output pngs survive in that directory,
  so whether the jobs ran elsewhere or never ran is unresolved.
- host records name only a loopback comfyui endpoint in the sdxl
  files themselves. the mcp lane record elsewhere names a single
  radeon gpu host (12gb class) with 4/4 presets passing and peak
  vram at 52-70% on 2026-05-06. no per-image seconds were recorded
  anywhere for local sdxl.
- conflicts: preset docs called the base checkpoint an unvalidated
  placeholder while the registry record said validated. the lab
  treats the checkpoint file name as a parameter slot, not a claim.

## ec2 gpu lane (launch log record, paraphrased)

- shapes used: g5.xlarge, g5.2xlarge, g6.xlarge in us-west-2,
  spot and on-demand. the launch log holds 61 rows (40 no-launch
  capacity outcomes, 9 running, 4 no-capacity, 4 waited, 3
  terminated, 1 stopped). three runs carry both a rate and
  ran-hours: g5.xlarge spot usd 0.8708/h x 2.19h, g5.2xlarge
  on-demand usd 1.212/h x 6.09h, g5.2xlarge spot usd 0.8208/h x
  2.63h. computed sum 10.91 instance-hours, about usd 11.45.
  these are price-times-hours arithmetic, never billed totals.
- renders in that project clone: 448 images counted, including
  steamos rounds of 17, 81, 41, and 33 images. a second project
  used the same serve pattern for lora training rounds (58 round
  dirs, 220 sidecars, images archived off-clone).
- serve recipe recorded: sd_xl_base_1.0 base plus a trained lora at
  strength 0.8, euler_ancestral, 28 steps, cfg 5.5, on a 200gb root
  image; spot reclaim deletes the root, so renders stream off during
  the run. capacity was the standing failure (40 no-launch rows).
- conflicts: one host stop date differs by a day between the log
  note and the status record. both are left as recorded; dollars
  for runs without stop rows stay unresolved.

## bedrock lane (negative record)

- no bedrock sdxl invocation exists in the searched local surfaces.
  the adjacent bedrock image lane that does exist is a stability
  sd3.5 large invoke shape, legacy in us-west-2 at a price-book
  usd 0.08 per image, currently excluded by an explicit iam deny
  with actual spend usd 0 and zero successful plates. a first-party
  canvas model in the same record is end-of-life and refused.
- rule kept: the bedrock negative is bounded to searched surfaces.
  this lab claims no bedrock sdxl lane and prices none.
