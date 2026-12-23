from matcher.data_gen import generate

COUNTS = {"candidates.jsonl": 300, "jobs.jsonl": 60, "outcomes.jsonl": 1200}


def test_same_seed_same_bytes(tmp_path):
    generate(tmp_path / "a", seed=42)
    generate(tmp_path / "b", seed=42)
    for name, count in COUNTS.items():
        first = (tmp_path / "a" / name).read_bytes()
        assert first == (tmp_path / "b" / name).read_bytes()
        assert len(first.splitlines()) == count
