import json
from pathlib import Path

import pytest

from sdxl_lab.pricing import computed_examples_total, ec2_cost_usd, local_image_cost_usd

ROOT = Path(__file__).resolve().parents[1]


def test_computed_ec2_examples_match_launch_log_arithmetic():
    # rates times ran-hours from the recorded launch log; computed, not billed
    assert ec2_cost_usd("g5.xlarge spot", 2.19) == 1.91
    assert ec2_cost_usd("g5.2xlarge on-demand", 6.09) == 7.38
    assert ec2_cost_usd("g5.2xlarge spot", 2.63) == 2.16
    hours, usd = computed_examples_total()
    assert hours == pytest.approx(10.91)
    assert usd == pytest.approx(11.45)


def test_local_cost_stays_null():
    assert local_image_cost_usd(12.5) is None
    assert local_image_cost_usd(None) is None


def test_tasks_schema_and_fixture():
    doc = json.loads((ROOT / "evals" / "tasks.json").read_text())
    assert doc["version"] == 1
    assert doc["rules"]["no_live_calls_in_check"] is True
    assert doc["rules"]["live_calls_require_execute"] is True
    assert doc["rules"]["run_once"] is True
    ids = {track["id"] for track in doc["tracks"]}
    assert ids == {"sdxl-local-fixture", "sdxl-ec2-spot-fixture", "sdxl-turbo-backlog"}
    for track in doc["tracks"]:
        assert track["acceptance"]
        for task in track["tasks"]:
            assert (ROOT / "evals" / task / "prompt.txt").is_file()
            assert (ROOT / "evals" / task / "reference.txt").is_file()
