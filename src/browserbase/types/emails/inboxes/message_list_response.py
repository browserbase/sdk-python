# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ...._models import BaseModel
from .inbox_message import InboxMessage

__all__ = ["MessageListResponse"]


class MessageListResponse(BaseModel):
    data: List[InboxMessage]
    """The page of messages, newest stored first.

    A page can hold fewer than `limit` messages, or none, while `nextCursor` is set,
    so page until `nextCursor` is null. To poll, save the newest storedAt from the
    first page and pass it as storedAfter once paging is done.
    """

    limit: int

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor", default=None)
    """Cursor for the next page. null when there are no more."""
