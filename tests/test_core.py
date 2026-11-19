import numpy as np
import pandas as pd
import pytest

from mlproject.reproduce import main
from mlproject.seed import set_seed
from mlproject.splits import dedupe, safe_split


def test_seed_is_deterministic() -> None:
    set_seed(7)
    a = np.random.rand(3)
    set_seed(7)
    b = np.random.rand(3)
    assert np.array_equal(a, b)


def test_negative_seed_rejected() -> None:
    with pytest.raises(ValueError):
        set_seed(-1)


def test_dedupe_catches_case_and_whitespace_duplicates() -> None:
    df = pd.DataFrame({"text": ["Win  a PRIZE", "win a prize", "hello"], "y": [1, 1, 0]})
    assert len(dedupe(df, "text")) == 2


def test_no_text_leaks_across_split() -> None:
    texts = [f"msg {i}" for i in range(100)] * 2  # every message duplicated
    df = pd.DataFrame({"text": texts, "y": [i % 2 for i in range(200)]})
    train, test = safe_split(dedupe(df, "text"), "y", seed=0)
    assert set(train["text"]).isdisjoint(set(test["text"]))


def test_group_split_keeps_groups_apart() -> None:
    df = pd.DataFrame({"x": range(60), "y": [0, 1] * 30, "video": [i // 6 for i in range(60)]})
    train, test = safe_split(df, "y", group_col="video", seed=0)
    assert set(train["video"]).isdisjoint(set(test["video"]))


def test_reproduce_is_bit_identical(
    tmp_path: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)  # type: ignore[arg-type]
    assert main(seed=42) == main(seed=42)
