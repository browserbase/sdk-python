# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .listed_email_domain import ListedEmailDomain

__all__ = ["DomainListResponse"]


class DomainListResponse(BaseModel):
    data: List[ListedEmailDomain]
    """The page of domains, newest first."""

    limit: int

    next_cursor: Optional[str] = FieldInfo(alias="nextCursor", default=None)
    """Cursor for the next page. null when there are no more."""
