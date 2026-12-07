# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .context_cookie import ContextCookie

__all__ = ["CookieListResponse"]


class CookieListResponse(BaseModel):
    cookies: List[ContextCookie]

    saved_at: datetime = FieldInfo(alias="savedAt")
    """When the Context's cookies were last saved."""
