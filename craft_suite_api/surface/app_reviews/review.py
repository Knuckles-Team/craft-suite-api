"""One line of evidence for the effect of an app tool."""

from __future__ import annotations

from typing import NamedTuple

__all__ = ["AppReview"]


class AppReview(NamedTuple):
    """The documented effect of one app tool."""

    effect: str
    method: str
    reaches: str
    changes: str
