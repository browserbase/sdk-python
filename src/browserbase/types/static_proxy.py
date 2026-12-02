# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["StaticProxy"]


class StaticProxy(BaseModel):
    """A static proxy assigned to you."""

    id: str
    """Use as proxyId when creating a session."""

    ip: Optional[str] = None
    """The IP address websites see for this proxy.

    Omitted until Browserbase has checked the proxy.
    """
