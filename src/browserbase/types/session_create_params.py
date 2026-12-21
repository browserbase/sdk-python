# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "SessionCreateParams",
    "BrowserSettings",
    "BrowserSettingsContext",
    "BrowserSettingsViewport",
    "ProxiesUnionMember0",
    "ProxiesUnionMember0BrowserbaseProxyConfig",
    "ProxiesUnionMember0BrowserbaseProxyConfigGeolocation",
    "ProxiesUnionMember0ExternalProxyConfig",
    "ProxiesUnionMember0NoneProxyConfig",
    "ProxySettings",
    "Stagehand",
    "StagehandStagehandSettings",
    "StagehandStagehandSettingsClientInfo",
]


class SessionCreateParams(TypedDict, total=False):
    browser_settings: Annotated[BrowserSettings, PropertyInfo(alias="browserSettings")]

    extension_id: Annotated[str, PropertyInfo(alias="extensionId")]
    """The uploaded Extension ID.

    See [Upload Extension](/reference/api/upload-an-extension).
    """

    keep_alive: Annotated[bool, PropertyInfo(alias="keepAlive")]
    """Set to true to keep the session alive even after disconnections.

    Available on the Hobby Plan and above.
    """

    labels: SequenceNotStr[str]
    """Label names to assign after creation.

    Creates missing labels automatically. Assignment is best-effort and does not
    delay or fail session creation.
    """

    project_id: Annotated[str, PropertyInfo(alias="projectId")]
    """The Project ID.

    Can be found in [Settings](https://www.browserbase.com/settings). Optional - if
    not provided, the project will be inferred from the API key.
    """

    proxies: Union[Iterable[ProxiesUnionMember0], bool]
    """Proxy configuration.

    Can be true for default proxy, or an array of proxy configurations.
    """

    proxy_settings: Annotated[ProxySettings, PropertyInfo(alias="proxySettings")]
    """Supplementary proxy settings. Optional."""

    region: Literal["us-west-2", "us-east-1", "eu-central-1", "ap-southeast-1"]
    """The region where the Session should run."""

    stagehand: Stagehand
    """
    Set to true to load the browser extension the Stagehand SDK uses, provided by
    Browserbase, into the session. A Stagehand client can pass an object with its
    details instead, which also loads it.
    """

    api_timeout: Annotated[int, PropertyInfo(alias="timeout")]
    """Duration in seconds after which the session will automatically end.

    Defaults to the Project's `defaultTimeout`. Minimum 60 seconds, maximum 21600
    seconds (6 hours).
    """

    user_metadata: Annotated[Dict[str, object], PropertyInfo(alias="userMetadata")]
    """Arbitrary user metadata to attach to the session.

    To learn more about user metadata, see
    [User Metadata](/features/sessions#user-metadata).
    """


class BrowserSettingsContext(TypedDict, total=False):
    id: Required[str]
    """The Context ID."""

    persist: bool
    """Whether or not to persist the context after browsing. Defaults to `false`."""


class BrowserSettingsViewport(TypedDict, total=False):
    """The page's size.

    Without one, a session's page is 2560x1440, or 1280x720 with Verified (384x696 for mobile, 800x1200 for tablet). A Verified session keeps a custom viewport, up to 3840x2160, only if Browserbase turns on custom viewports for your project; otherwise it gets its platform's default. Any session's viewport is at most 16384x16384.
    """

    height: Required[int]
    """The height of the page in CSS pixels."""

    width: Required[int]
    """The width of the page in CSS pixels."""


class BrowserSettings(TypedDict, total=False):
    advanced_stealth: Annotated[bool, PropertyInfo(alias="advancedStealth")]
    """Advanced Browser Stealth Mode. Deprecated: use `verified` instead."""

    allowed_domains: Annotated[SequenceNotStr[str], PropertyInfo(alias="allowedDomains")]
    """An optional list of allowed domains for the session.

    If you pass one or more domains, Browserbase restricts top-level (main-frame)
    page navigations to the listed domains and their subdomains. For example,
    `example.com` also permits `www.example.com` and `a.b.example.com`, but not
    `notexample.com`. Matching is domain-based, not full-URL. An empty list (the
    default) disables the restriction entirely. Browserbase enforces only main-frame
    navigations; it does not block iframe/subframe loads or other in-page resource
    requests (images, scripts, XHR, etc.).
    """

    block_ads: Annotated[bool, PropertyInfo(alias="blockAds")]
    """Enable or disable ad blocking in the browser. Defaults to `false`."""

    captcha_image_selector: Annotated[str, PropertyInfo(alias="captchaImageSelector")]
    """Custom selector for captcha image.

    See [Custom Captcha Solving](/features/stealth-mode#custom-captcha-solving)
    """

    captcha_input_selector: Annotated[str, PropertyInfo(alias="captchaInputSelector")]
    """Custom selector for captcha input.

    See [Custom Captcha Solving](/features/stealth-mode#custom-captcha-solving)
    """

    context: BrowserSettingsContext

    extension_id: Annotated[str, PropertyInfo(alias="extensionId")]
    """The uploaded Extension ID.

    See [Upload Extension](/reference/api/upload-an-extension).
    """

    ignore_certificate_errors: Annotated[bool, PropertyInfo(alias="ignoreCertificateErrors")]
    """
    Set `true` to ignore TLS certificate errors in the browser session (for example,
    to reach hosts with expired or self-signed certificates). When omitted, your
    project's default applies.
    """

    log_session: Annotated[bool, PropertyInfo(alias="logSession")]
    """Enable or disable session logging. Defaults to `true`."""

    os: Literal["windows", "mac", "linux", "mobile", "tablet"]
    """Operating system for stealth mode.

    Valid values: windows, mac, linux, mobile, tablet
    """

    record_session: Annotated[bool, PropertyInfo(alias="recordSession")]
    """Enable or disable session recording. Defaults to `true`."""

    risk_policy_id: Annotated[str, PropertyInfo(alias="riskPolicyId")]
    """Navigation policy to enforce for the session.

    Must belong to the session's project and be enabled. The session keeps the
    policy as it was when the session started; later edits apply to sessions that
    start afterwards. Browserbase enforces it only when navigation policy
    enforcement is enabled for the project.
    """

    size: Literal["regular", "large", "xlarge"]
    """Size of the browser.

    Larger sizes provide more resources to improve performance for intensive tasks.
    Defaults to `regular`. Browserbase records `large` and `xlarge` sessions as a
    single video of all tabs; see
    [Large and xlarge sessions](https://docs.browserbase.com/platform/browser/observability/session-replay#large-and-xlarge-sessions).
    """

    solve_captchas: Annotated[bool, PropertyInfo(alias="solveCaptchas")]
    """Enable or disable captcha solving in the browser. Defaults to `true`."""

    verified: bool
    """Verified Browser Mode"""

    viewport: BrowserSettingsViewport
    """The page's size.

    Without one, a session's page is 2560x1440, or 1280x720 with Verified (384x696
    for mobile, 800x1200 for tablet). A Verified session keeps a custom viewport, up
    to 3840x2160, only if Browserbase turns on custom viewports for your project;
    otherwise it gets its platform's default. Any session's viewport is at most
    16384x16384.
    """


class ProxiesUnionMember0BrowserbaseProxyConfigGeolocation(TypedDict, total=False):
    """Geographic location for the proxy. Optional."""

    country: Required[str]
    """Country code in ISO 3166-1 alpha-2 format"""

    city: str
    """Name of the city. Use spaces for multi-word city names. Optional."""

    state: str
    """US state code (2 characters). Must also specify US as the country. Optional."""


class ProxiesUnionMember0BrowserbaseProxyConfig(TypedDict, total=False):
    type: Required[Literal["browserbase"]]
    """Type of proxy.

    Always use 'browserbase' for the Browserbase managed proxy network.
    """

    domain_pattern: Annotated[str, PropertyInfo(alias="domainPattern")]
    """Domain pattern for which this proxy should be used.

    If omitted, defaults to all domains. Optional.
    """

    geolocation: ProxiesUnionMember0BrowserbaseProxyConfigGeolocation
    """Geographic location for the proxy. Optional."""

    proxy_id: Annotated[str, PropertyInfo(alias="proxyId")]
    """ID of a managed static proxy assigned to your organization.

    Cannot be combined with geolocation.
    """


class ProxiesUnionMember0ExternalProxyConfig(TypedDict, total=False):
    server: Required[str]
    """Server URL for external proxy. Required."""

    type: Required[Literal["external"]]
    """Type of proxy. Always 'external' for this config."""

    domain_pattern: Annotated[str, PropertyInfo(alias="domainPattern")]
    """Domain pattern for which this proxy should be used.

    If omitted, defaults to all domains. Optional.
    """

    password: str
    """Password for external proxy authentication. Optional."""

    username: str
    """Username for external proxy authentication. Optional."""


class ProxiesUnionMember0NoneProxyConfig(TypedDict, total=False):
    type: Required[Literal["none"]]
    """Type of proxy. Always 'none' for this config."""

    domain_pattern: Annotated[str, PropertyInfo(alias="domainPattern")]
    """Domain pattern for which this proxy should be used.

    If omitted, defaults to all domains. Optional.
    """


ProxiesUnionMember0: TypeAlias = Union[
    ProxiesUnionMember0BrowserbaseProxyConfig,
    ProxiesUnionMember0ExternalProxyConfig,
    ProxiesUnionMember0NoneProxyConfig,
]


class ProxySettings(TypedDict, total=False):
    """Supplementary proxy settings. Optional."""

    ca_certificates: Annotated[SequenceNotStr[str], PropertyInfo(alias="caCertificates")]
    """The TLS certificate IDs to trust. Optional."""


class StagehandStagehandSettingsClientInfo(TypedDict, total=False):
    """The Stagehand client that created the session."""

    name: Required[str]
    """Name of the Stagehand client."""

    version: Required[str]
    """Version of the Stagehand client."""


class StagehandStagehandSettings(TypedDict, total=False):
    """Details a Stagehand client sends about itself.

    The API returns 400 for keys it does not recognize.
    """

    client_info: Annotated[StagehandStagehandSettingsClientInfo, PropertyInfo(alias="clientInfo")]
    """The Stagehand client that created the session."""

    extension_fingerprint: Annotated[str, PropertyInfo(alias="extensionFingerprint")]
    """
    SHA-256 fingerprint of the Stagehand extension build the client ships with, as
    64 lowercase hex characters. The API does not verify it.
    """

    protocol_version: Annotated[str, PropertyInfo(alias="protocolVersion")]
    """The Stagehand protocol version the client speaks, as a SemVer 2.0.0 string."""


Stagehand: TypeAlias = Union[StagehandStagehandSettings, bool]
