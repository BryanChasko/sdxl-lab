from sdxl_lab.workflow import BASE_PRESET, TURBO_PRESET, build_txt2img_graph


def test_graph_is_the_8_node_map_with_all_params_explicit():
    graph = build_txt2img_graph("a red cube on a table", seed=101)
    assert set(graph) == {"1", "3", "4", "5", "6", "7", "8"}
    sampler = graph["3"]
    assert sampler["class_type"] == "KSampler"
    inputs = sampler["inputs"]
    assert inputs["seed"] == 101
    assert inputs["steps"] == BASE_PRESET["steps"]
    assert inputs["cfg"] == BASE_PRESET["cfg"]
    assert inputs["sampler_name"] == BASE_PRESET["sampler"]
    assert inputs["scheduler"] == BASE_PRESET["scheduler"]
    assert inputs["model"] == ["1", 0]
    assert inputs["positive"] == ["6", 0]
    assert inputs["negative"] == ["7", 0]
    assert inputs["latent_image"] == ["5", 0]
    assert graph["1"]["inputs"]["ckpt_name"] == "sd_xl_base_1.0.safetensors"
    assert graph["6"]["inputs"]["text"] == "a red cube on a table"
    assert "watermark" in graph["7"]["inputs"]["text"]


def test_turbo_preset_overrides_every_axis():
    graph = build_txt2img_graph("a blue cube", seed=202, **TURBO_PRESET)
    inputs = graph["3"]["inputs"]
    assert graph["1"]["inputs"]["ckpt_name"] == "DreamShaperXL_Turbo_V2.safetensors"
    assert inputs["steps"] == 8
    assert inputs["cfg"] == 2.0
    assert inputs["sampler_name"] == "euler"
    assert inputs["scheduler"] == "normal"
    assert graph["5"]["inputs"]["width"] == 1344
    assert graph["5"]["inputs"]["height"] == 768


def test_explicit_steps_win_over_preset():
    graph = build_txt2img_graph("x", seed=1, steps=25)
    assert graph["3"]["inputs"]["steps"] == 25
