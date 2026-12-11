# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from .inbox import Inbox
from ..._models import BaseModel

__all__ = ["InboxListResponse"]


class InboxListResponse(BaseModel):
    data: List[Inbox]
    """The page of inboxes, newest first."""

    limit: int

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor", default=None)
    """Cursor for the next page. null when there are no more."""
