# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["EmailDomain", "DNSRecord"]


class DNSRecord(BaseModel):
    """A DNS record to add at your DNS provider."""

    name: str
    """Host name of the record, relative to the registrable domain.

    For `agents.example.com`, the MX record name is `agents`.
    """

    priority: Optional[int] = None
    """MX preference. null for a TXT record."""

    purpose: Literal["dkim", "receiving_mx"]
    """`dkim` proves that you control the domain.

    `receiving_mx` sends the domain's email to Browserbase.
    """

    status: Literal["pending", "verified", "failed"]

    type: Literal["MX", "TXT"]

    value: str


class EmailDomain(BaseModel):
    """A domain on which the project receives email.

    Inboxes can use it once it is verified.
    """

    id: str
    """Unique identifier for the domain."""

    created_at: datetime = FieldInfo(alias="createdAt")

    dns_records: List[DNSRecord] = FieldInfo(alias="dnsRecords")
    """The records to add. Empty unless status is `pending`."""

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
