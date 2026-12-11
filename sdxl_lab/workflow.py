"""the 8-node comfyui txt2img graph as a parameterization template.

node map (stable across every preset we have run):
1 CheckpointLoaderSimple -> 3 KSampler (model 1.0, positive 6.0,
negative 7.0, latent 5.0), 5 EmptyLatentImage -> 4 VAEDecode
(vae 1.2) -> 8 SaveImage. CLIP text nodes 6/7 share clip 1.1.

two parameter axes are recorded history, not taste:
- base lane: sd_xl_base_1.0, dpmpp_2m/karras, steps 20, cfg 7.0,
  1024x1024 (direct runs; a 25-step variant was intended once and the
  png-embedded prompt showed 20 actually ran, so the template here
  keeps steps explicit per call, never assumed).
- turbo lane: DreamShaperXL_Turbo_V2, euler/normal, steps 8, cfg 2.0,
  1344x768 (backlog jobs, seeds 101..606).
"""

BASE_PRESET = {
    "ckpt": "sd_xl_base_1.0.safetensors",
    "sampler": "dpmpp_2m",
    "scheduler": "karras",
    "steps": 20,
    "cfg": 7.0,
    "denoise": 1.0,
    "width": 1024,
    "height": 1024,
}

TURBO_PRESET = {
    "ckpt": "DreamShaperXL_Turbo_V2.safetensors",
    "sampler": "euler",
    "scheduler": "normal",
    "steps": 8,
    "cfg": 2.0,
    "denoise": 1.0,
    "width": 1344,
    "height": 768,
}

DEFAULT_NEGATIVE = "text, letters, watermark, logo"


def build_txt2img_graph(
    positive,
    negative=DEFAULT_NEGATIVE,
    seed=0,
    filename_prefix="sdxl-lab",
    **preset_overrides,
):
    """one graph dict with every run parameter explicit in the sampler
    and latent nodes. preset_overrides may set ckpt, sampler,
    scheduler, steps, cfg, denoise, width, height."""
    params = {**BASE_PRESET, **preset_overrides}
    return {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": params["ckpt"]}},
        "3": {
            "class_type": "KSampler",
            "inputs": {
                "model": ["1", 0],
                "positive": ["6", 0],
                "negative": ["7", 0],
                "latent_image": ["5", 0],
                "seed": seed,
                "steps": params["steps"],
                "cfg": params["cfg"],
                "sampler_name": params["sampler"],
                "scheduler": params["scheduler"],
                "denoise": params["denoise"],
            },
        },
        "4": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["1", 2]}},
        "5": {
            "class_type": "EmptyLatentImage",
            "inputs": {"width": params["width"], "height": params["height"], "batch_size": 1},
        },
        "6": {
            "class_type": "CLIPTextEncode",
            "inputs": {"text": positive, "clip": ["1", 1]},
        },
        "7": {
            "class_type": "CLIPTextEncode",
            "inputs": {"text": negative, "clip": ["1", 1]},
        },
        "8": {
            "class_type": "SaveImage",
            "inputs": {"images": ["4", 0], "filename_prefix": filename_prefix},
        },
    }
