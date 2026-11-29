"""research_decorrelation: off is a no-op; contrarian frames only the last member of a full roster."""

import pytest

from metaculus_bot.research_decorrelation import (
    CONTRARIAN_PREAMBLE,
    RESEARCH_DECORRELATION_ENV,
    decorrelation_mode,
    research_for_forecaster,
)

RESEARCH = "## Research\nSome findings."


def test_off_leaves_every_member_unchanged() -> None:
    assert [research_for_forecaster(RESEARCH, i, 3, "off") for i in range(3)] == [RESEARCH] * 3


def test_contrarian_frames_only_the_last_member() -> None:
    out = [research_for_forecaster(RESEARCH, i, 3, "contrarian") for i in range(3)]
    assert out[:2] == [RESEARCH, RESEARCH]
    assert out[2] == CONTRARIAN_PREAMBLE + RESEARCH
    assert out[2].endswith(RESEARCH)  # framing adds, never removes, research


@pytest.mark.parametrize("size", [1, 2])
def test_contrarian_skips_small_rosters(size: int) -> None:
    assert all(research_for_forecaster(RESEARCH, i, size, "contrarian") == RESEARCH for i in range(size))


@pytest.mark.parametrize(
    ("raw", "expected"),
    [(None, "off"), ("", "off"), ("CONTRARIAN", "contrarian"), (" contrarian ", "contrarian"), ("bogus", "off")],
)
def test_mode_parsing(monkeypatch: pytest.MonkeyPatch, raw: str | None, expected: str) -> None:
    if raw is None:
        monkeypatch.delenv(RESEARCH_DECORRELATION_ENV, raising=False)
    else:
        monkeypatch.setenv(RESEARCH_DECORRELATION_ENV, raw)
    assert decorrelation_mode() == expected
