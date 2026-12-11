# cost and usage projections: sdxl

status: local per-image cost is null (no seconds-per-image record
exists). ec2 figures below are computed from the launch log rates
and ran-hours, labeled computed, never billed.

## local comfyui lane (owned gpu)

- known: 4 presets pass on a 12gb-class radeon host at 52-70% peak
  vram (record dated 2026-05-06). unknown: seconds per image, so
  cost per image is null here. `local_image_cost_usd` returns None
  even with seconds supplied, because no owned-gpu hourly rate is
  sourced; seconds times a guessed rate would be a fake price.
- first live run in this repo must record wall seconds per image
  next to the sidecar seed. that closes the seconds null; the usd
  null closes only with a sourced host rate.

## ec2 lane (computed from the launch log)

| shape                    | usd/h  | ran-hours | computed usd |
| ------------------------ | ------ | --------- | ------------ |
| g5.xlarge spot           | 0.8708 | 2.19      | 1.91         |
| g5.2xlarge on-demand     | 1.212  | 6.09      | 7.38         |
| g5.2xlarge spot          | 0.8208 | 2.63      | 2.16         |
| total (those three runs) |        | 10.91     | 11.45        |

- rates without stop rows (g6.xlarge spot 0.7217/h, a later g5
  spot at 0.5483/h, steamos on-demand g5.xlarge at 1.006/h) have
  unresolved dollars and stay out of the total.
- usage volumes from the same record: 448 images in the project
  clone, launch outcomes dominated by capacity (40 no-launch rows
  against 13 hosts that ran). per-image ec2 cost is therefore
  instance-hours divided by images landed before reclaim, and
  capacity waits are part of the real cost shape even though they
  bill nothing.
- rule: quote computed figures with the word computed attached.
  never present the usd 11.45 sum as billed spend.

## bedrock lane

none. no bedrock sdxl call exists in the searched records, and the
adjacent sd3.5 lane spent usd 0 under an iam deny. see
[references/official.md](references/official.md).
