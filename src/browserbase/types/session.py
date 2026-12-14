# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["Session", "RiskPolicy"]


class RiskPolicy(BaseModel):
    """The navigation policy the Session ran under.

    Absent when the Session ran without a navigation policy.
    """

    id: str
    """
    The navigation policy's ID: the `browserSettings.riskPolicyId` you sent, or your
    project's default if you sent none.
    """

    version: Optional[int] = None
    """The version of the policy the Session ran under.

    A policy starts at version 1 and each update makes the next one. A Session
    created before policies had versions has version 1, the policy as it stood when
    versions began.
    """


class Session(BaseModel):
    id: str

    created_at: datetime = FieldInfo(alias="createdAt")

    expires_at: datetime = FieldInfo(alias="expiresAt")

    keep_alive: bool = FieldInfo(alias="keepAlive")
    """Indicates if the Session was created to be kept alive upon disconnections"""

    project_id: str = FieldInfo(alias="projectId")
    """The Project ID linked to the Session."""

    proxy_bytes: int = FieldInfo(alias="proxyBytes")
    """Bytes used via the [Proxy](/features/stealth-mode#proxies-and-residential-ips)"""

    region: Literal["us-west-2", "us-east-1", "eu-central-1", "ap-southeast-1"]
    """The region where the Session is running."""

    started_at: datetime = FieldInfo(alias="startedAt")

    status: Literal["PENDING", "RUNNING", "ERROR", "TIMED_OUT", "COMPLETED"]

    updated_at: datetime = FieldInfo(alias="updatedAt")

    context_id: Optional[str] = FieldInfo(alias="contextId", default=None)
    """Optional. The Context linked to the Session."""

    ended_at: Optional[datetime] = FieldInfo(alias="endedAt", default=None)

    risk_policy: Optional[RiskPolicy] = FieldInfo(alias="riskPolicy", default=None)
    """The navigation policy the Session ran under.

    Absent when the Session ran without a navigation policy.
    """

    size: Optional[Literal["regular", "large", "xlarge"]] = None
    """Size of the browser used for the session."""

    user_metadata: Optional[Dict[str, object]] = FieldInfo(alias="userMetadata", default=None)
    """Arbitrary user metadata to attach to the session.

    To learn more about user metadata, see
    [User Metadata](/features/sessions#user-metadata).
    """
