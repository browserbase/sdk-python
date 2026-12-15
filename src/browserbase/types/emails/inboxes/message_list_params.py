# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["MessageListParams"]


class MessageListParams(TypedDict, total=False):
    cursor: str
    """Cursor from a previous response's `nextCursor`.

    Pass the same storedAfter with it.
    """

    limit: int
    """Maximum number of results to return."""

    stored_after: Annotated[Union[str, datetime], PropertyInfo(alias="storedAfter", format="iso8601")]
    """
    Return only messages stored strictly after this time, such as the newest
    `storedAt` you have seen.
    """
