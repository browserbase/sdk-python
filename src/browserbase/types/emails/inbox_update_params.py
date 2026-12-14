# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["InboxUpdateParams"]


class InboxUpdateParams(TypedDict, total=False):
    name: Required[Optional[str]]
    """Display name for the inbox."""
