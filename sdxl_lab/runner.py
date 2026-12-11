"""comfyui runner mechanics with the transport injected.

the pattern that survived in private use: post the graph, poll
/history until outputs land, fetch via /view, skip a destination that
already exists above the size floor, and report the sha256 prefix.
the dead update line and the silent history-exception swallow from
the early backlog runner are fixed here: history errors raise, and
the caller decides retries."""

import hashlib

SKIP_EXISTING_ABOVE_BYTES = 50_000


def should_skip(existing_size):
    """an existing destination above the floor is reused, not rerun.
    None or a small file means run it."""
    return existing_size is not None and existing_size > SKIP_EXISTING_ABOVE_BYTES


def run_graph(graph, transport, existing_size=None, max_polls=240):
    """transport provides post_prompt(graph)->prompt_id,
    get_history(prompt_id)->dict, fetch_image(entry)->bytes.
    returns (image_bytes, sha256_hex) or ('skipped', None)."""
    if should_skip(existing_size):
        return "skipped", None
    prompt_id = transport.post_prompt(graph)
    for _ in range(max_polls):
        history = transport.get_history(prompt_id)
        entry = (history or {}).get(prompt_id) or {}
        outputs = entry.get("outputs") or {}
        for node_out in outputs.values():
            images = node_out.get("images") if isinstance(node_out, dict) else None
            if images:
                data = transport.fetch_image(images[0])
                return data, hashlib.sha256(data).hexdigest()
    raise TimeoutError(f"prompt {prompt_id} produced no image in {max_polls} polls")


def make_sidecar(
    filename,
    sha256,
    nbytes,
    seed,
    ckpt,
    sampler,
    steps,
    cfg,
    width,
    height,
    sources=(),
    transforms=(),
):
    """the provenance sidecar every shipped image carries. no sidecar,
    no ship: seed and graph parameters live here, next to the output."""
    return {
        "file": filename,
        "sha256": sha256,
        "bytes": nbytes,
        "seed": seed,
        "checkpoint": ckpt,
        "sampler": sampler,
        "steps": steps,
        "cfg": cfg,
        "size": [width, height],
        "sources": list(sources),
        "transforms": list(transforms),
    }
