"""sdxl lab: comfyui workflow graphs, runner, sidecars, and computed
ec2 costs. see README.md for the decision frame."""

from sdxl_lab.pricing import computed_examples_total, ec2_cost_usd, local_image_cost_usd
from sdxl_lab.runner import make_sidecar, run_graph, should_skip
from sdxl_lab.workflow import BASE_PRESET, TURBO_PRESET, build_txt2img_graph

__all__ = [
    "BASE_PRESET",
    "TURBO_PRESET",
    "build_txt2img_graph",
    "computed_examples_total",
    "ec2_cost_usd",
    "local_image_cost_usd",
    "make_sidecar",
    "run_graph",
    "should_skip",
]
