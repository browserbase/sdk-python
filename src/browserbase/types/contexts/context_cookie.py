# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ContextCookie"]


class ContextCookie(BaseModel):
    """A cookie saved in a Context. Cookie values are not returned."""

    domain: str
    """The cookie's domain. A leading dot means the cookie is sent to subdomains too."""

    expires: float
    """When the cookie expires, in Unix seconds. -1 for session cookies."""

    http_only: bool = FieldInfo(alias="httpOnly")

    name: str

    path: str

    same_site: Literal["Strict", "Lax", "None"] = FieldInfo(alias="sameSite")

    secure: bool

    partition_key: Optional[str] = FieldInfo(alias="partitionKey", default=None)
    """For partitioned (CHIPS) cookies, the top-level site the cookie was set under."""
