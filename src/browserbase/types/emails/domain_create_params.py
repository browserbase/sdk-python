# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["DomainCreateParams"]


class DomainCreateParams(TypedDict, total=False):
    domain: Required[str]
    """The domain to connect, such as `agents.example.com`.

    It must not be a public suffix, such as `com` or `co.uk`.
    """
