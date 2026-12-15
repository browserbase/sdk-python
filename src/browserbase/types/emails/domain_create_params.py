# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["DomainCreateParams"]


class DomainCreateParams(TypedDict, total=False):
    domain: Required[str]
    """The domain to connect, such as `agents.example.com`.

    A domain or subdomain you own works; a public suffix on its own, such as `com`
    or `co.uk`, does not.
    """
