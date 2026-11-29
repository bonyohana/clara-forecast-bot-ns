"""Per-forecaster research framing, to decorrelate the ensemble.

Why: docs/performance_analysis.md's postmortems find the worst misses arrive
with every model agreeing on one shared briefing. The median of correlated
forecasters is barely better than one forecaster. This module lets one roster
member read the same research under an adversarial frame, so at least one
voice has been asked to argue the other side before the median is taken.

Modes (env ``RESEARCH_DECORRELATION``):
- ``off`` (default): every forecaster gets the research unchanged; prod is untouched.
- ``contrarian``: the last forecaster gets CONTRARIAN_PREAMBLE before the research.
  Applied only when the roster has at least CONTRARIAN_MIN_ROSTER members, so the
  median of a full roster is still anchored by unframed forecasters.

Pure functions only: the forecaster wires them in, tests drive them directly.
"""

import os

RESEARCH_DECORRELATION_ENV: str = "RESEARCH_DECORRELATION"
MODES: tuple[str, ...] = ("off", "contrarian")
CONTRARIAN_MIN_ROSTER: int = 3

CONTRARIAN_PREAMBLE: str = (
    "## Your role in this ensemble\n"
    "Other forecasters are reading this same briefing. Your job is to be the one who checks it. "
    "Before you forecast: (1) state in one sentence the conclusion the briefing seems to point to; "
    "(2) list the strongest evidence and base rates AGAINST that conclusion, including what the "
    "briefing omits, how stale its sources are, and how questions like this usually resolve; "
    "(3) only then give your own calibrated forecast. Do not be contrarian for its own sake: if the "
    "case against is weak, say so and forecast accordingly.\n\n"
)


def decorrelation_mode() -> str:
    """The configured mode; an unknown value falls back to ``off`` rather than failing a run."""
    raw = os.getenv(RESEARCH_DECORRELATION_ENV, "off").strip().lower()
    return raw if raw in MODES else "off"


def research_for_forecaster(research: str, index: int, roster_size: int, mode: str) -> str:
    """The research text forecaster ``index`` (0-based) of ``roster_size`` should read."""
    if mode == "contrarian" and roster_size >= CONTRARIAN_MIN_ROSTER and index == roster_size - 1:
        return CONTRARIAN_PREAMBLE + research
    return research
