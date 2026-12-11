import pytest

from sdxl_lab.runner import make_sidecar, run_graph, should_skip


class FakeTransport:
    def __init__(self, polls_before_ready=2):
        self.polls = 0
        self.polls_before_ready = polls_before_ready
        self.posted = None

    def post_prompt(self, graph):
        self.posted = graph
        return "prompt-1"

    def get_history(self, prompt_id):
        self.polls += 1
        if self.polls <= self.polls_before_ready:
            return {}
        return {prompt_id: {"outputs": {"8": {"images": [{"filename": "x.png"}]}}}}

    def fetch_image(self, entry):
        assert entry["filename"] == "x.png"
        return b"fake-png-bytes"


def test_run_graph_polls_then_fetches_and_hashes():
    fake = FakeTransport()
    data, sha = run_graph({"1": {}}, fake)
    assert data == b"fake-png-bytes"
    assert len(sha) == 64
    assert fake.polls == 3


def test_existing_large_output_is_skipped_without_posting():
    fake = FakeTransport()
    result, sha = run_graph({"1": {}}, fake, existing_size=60_000)
    assert result == "skipped"
    assert sha is None
    assert fake.posted is None


def test_should_skip_floor():
    assert should_skip(50_001) is True
    assert should_skip(50_000) is False
    assert should_skip(None) is False
    assert should_skip(0) is False


def test_run_graph_times_out():
    fake = FakeTransport(polls_before_ready=999)
    with pytest.raises(TimeoutError):
        run_graph({"1": {}}, fake, max_polls=3)


def test_sidecar_carries_seed_and_params():
    side = make_sidecar(
        "out.png",
        "ab" * 32,
        1234,
        101,
        "sd_xl_base_1.0.safetensors",
        "dpmpp_2m",
        20,
        7.0,
        1024,
        1024,
    )
    assert side["seed"] == 101
    assert side["checkpoint"] == "sd_xl_base_1.0.safetensors"
    assert side["size"] == [1024, 1024]
    assert side["sha256"] == "ab" * 32
