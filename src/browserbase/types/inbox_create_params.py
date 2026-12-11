# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["InboxCreateParams"]


class InboxCreateParams(TypedDict, total=False):
    address: Required[str]
    """Email address for the inbox.

    It must be on one of the project's verified domains. Stored lowercase.
    """

    name: str
    """Display name for the inbox."""
