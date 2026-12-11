# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["ListedEmailDomain"]


class ListedEmailDomain(BaseModel):
    """A domain in a list.

    It has no DNS records. Its status shows the last check. To get a current status, read the domain or verify it.
    """

    id: str
    """Unique identifier for the domain."""

    created_at: datetime = FieldInfo(alias="createdAt")

    domain: str
    """The domain name, lowercase. Punycode when internationalized."""

    expires_at: Optional[datetime] = FieldInfo(alias="expiresAt", default=None)
    """When the unverified claim on the domain lapses.

    null unless `pending`. After this time, another project can connect the domain.
    """

    project_id: str = FieldInfo(alias="projectId")
    """The project the domain belongs to."""

    status: Literal["pending", "verified", "failed"]

    updated_at: datetime = FieldInfo(alias="updatedAt")

    verified_at: Optional[datetime] = FieldInfo(alias="verifiedAt", default=None)
    """When the domain was verified. null unless `verified`."""
