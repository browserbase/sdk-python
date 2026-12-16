# Certificates

Types:

```python
from browserbase.types import Certificate, CertificateListResponse
```

Methods:

- <code title="post /v1/certificates">client.certificates.<a href="./src/browserbase/resources/certificates.py">create</a>(\*\*<a href="src/browserbase/types/certificate_create_params.py">params</a>) -> <a href="./src/browserbase/types/certificate.py">Certificate</a></code>
- <code title="get /v1/certificates/{id}">client.certificates.<a href="./src/browserbase/resources/certificates.py">retrieve</a>(id) -> <a href="./src/browserbase/types/certificate.py">Certificate</a></code>
- <code title="get /v1/certificates">client.certificates.<a href="./src/browserbase/resources/certificates.py">list</a>() -> <a href="./src/browserbase/types/certificate_list_response.py">CertificateListResponse</a></code>
- <code title="delete /v1/certificates/{id}">client.certificates.<a href="./src/browserbase/resources/certificates.py">delete</a>(id) -> None</code>

# Contexts

Types:

```python
from browserbase.types import Context, ContextCreateResponse, ContextUpdateResponse
```

Methods:

- <code title="post /v1/contexts">client.contexts.<a href="./src/browserbase/resources/contexts/contexts.py">create</a>(\*\*<a href="src/browserbase/types/context_create_params.py">params</a>) -> <a href="./src/browserbase/types/context_create_response.py">ContextCreateResponse</a></code>
- <code title="get /v1/contexts/{id}">client.contexts.<a href="./src/browserbase/resources/contexts/contexts.py">retrieve</a>(id) -> <a href="./src/browserbase/types/context.py">Context</a></code>
- <code title="put /v1/contexts/{id}">client.contexts.<a href="./src/browserbase/resources/contexts/contexts.py">update</a>(id) -> <a href="./src/browserbase/types/context_update_response.py">ContextUpdateResponse</a></code>
- <code title="delete /v1/contexts/{id}">client.contexts.<a href="./src/browserbase/resources/contexts/contexts.py">delete</a>(id) -> None</code>

## Cookies

Types:

```python
from browserbase.types.contexts import ContextCookie, CookieListResponse
```

Methods:

- <code title="get /v1/contexts/{id}/cookies">client.contexts.cookies.<a href="./src/browserbase/resources/contexts/cookies.py">list</a>(id) -> <a href="./src/browserbase/types/contexts/cookie_list_response.py">CookieListResponse</a></code>

# Downloads

Types:

```python
from browserbase.types import Download
```

Methods:

- <code title="get /v1/downloads/{id}">client.downloads.<a href="./src/browserbase/resources/downloads.py">retrieve</a>(id) -> <a href="./src/browserbase/types/download.py">Download</a></code>
- <code title="get /v1/downloads">client.downloads.<a href="./src/browserbase/resources/downloads.py">list</a>(\*\*<a href="src/browserbase/types/download_list_params.py">params</a>) -> <a href="./src/browserbase/types/download.py">SyncOffsetPage[Download]</a></code>
- <code title="delete /v1/downloads/{id}">client.downloads.<a href="./src/browserbase/resources/downloads.py">delete</a>(id) -> None</code>
- <code title="get /v1/downloads/{id}">client.downloads.<a href="./src/browserbase/resources/downloads.py">download</a>(id) -> BinaryAPIResponse</code>

# Extensions

Types:

```python
from browserbase.types import Extension
```

Methods:

- <code title="post /v1/extensions">client.extensions.<a href="./src/browserbase/resources/extensions.py">create</a>(\*\*<a href="src/browserbase/types/extension_create_params.py">params</a>) -> <a href="./src/browserbase/types/extension.py">Extension</a></code>
- <code title="get /v1/extensions/{id}">client.extensions.<a href="./src/browserbase/resources/extensions.py">retrieve</a>(id) -> <a href="./src/browserbase/types/extension.py">Extension</a></code>
- <code title="delete /v1/extensions/{id}">client.extensions.<a href="./src/browserbase/resources/extensions.py">delete</a>(id) -> None</code>

# FetchAPI

Types:

```python
from browserbase.types import FetchAPICreateResponse
```

Methods:

- <code title="post /v1/fetch">client.fetch_api.<a href="./src/browserbase/resources/fetch_api.py">create</a>(\*\*<a href="src/browserbase/types/fetch_api_create_params.py">params</a>) -> <a href="./src/browserbase/types/fetch_api_create_response.py">FetchAPICreateResponse</a></code>

# Functions

## Secrets

Types:

```python
from browserbase.types.functions import SecretListResponse
```

Methods:

- <code title="get /v1/functions/{id}/secrets">client.functions.secrets.<a href="./src/browserbase/resources/functions/secrets.py">list</a>(id, \*\*<a href="src/browserbase/types/functions/secret_list_params.py">params</a>) -> <a href="./src/browserbase/types/functions/secret_list_response.py">SecretListResponse</a></code>
- <code title="post /v1/functions/{id}/secrets">client.functions.secrets.<a href="./src/browserbase/resources/functions/secrets.py">attach</a>(id, \*\*<a href="src/browserbase/types/functions/secret_attach_params.py">params</a>) -> None</code>
- <code title="delete /v1/functions/{id}/secrets/{secretId}">client.functions.secrets.<a href="./src/browserbase/resources/functions/secrets.py">detach</a>(secret_id, \*, id) -> None</code>

# Labels

Types:

```python
from browserbase.types import Label, LabelListResponse
```

Methods:

- <code title="post /v1/labels">client.labels.<a href="./src/browserbase/resources/labels.py">create</a>(\*\*<a href="src/browserbase/types/label_create_params.py">params</a>) -> <a href="./src/browserbase/types/label.py">Label</a></code>
- <code title="patch /v1/labels/{labelId}">client.labels.<a href="./src/browserbase/resources/labels.py">update</a>(label_id, \*\*<a href="src/browserbase/types/label_update_params.py">params</a>) -> <a href="./src/browserbase/types/label.py">Label</a></code>
- <code title="get /v1/labels">client.labels.<a href="./src/browserbase/resources/labels.py">list</a>(\*\*<a href="src/browserbase/types/label_list_params.py">params</a>) -> <a href="./src/browserbase/types/label_list_response.py">LabelListResponse</a></code>
- <code title="delete /v1/labels/{labelId}">client.labels.<a href="./src/browserbase/resources/labels.py">delete</a>(label_id) -> None</code>

# Projects

Types:

```python
from browserbase.types import Project, ProjectUsage, ProjectListResponse
```

Methods:

- <code title="get /v1/projects/{id}">client.projects.<a href="./src/browserbase/resources/projects.py">retrieve</a>(id) -> <a href="./src/browserbase/types/project.py">Project</a></code>
- <code title="get /v1/projects">client.projects.<a href="./src/browserbase/resources/projects.py">list</a>() -> <a href="./src/browserbase/types/project_list_response.py">ProjectListResponse</a></code>
- <code title="get /v1/projects/{id}/usage">client.projects.<a href="./src/browserbase/resources/projects.py">usage</a>(id) -> <a href="./src/browserbase/types/project_usage.py">ProjectUsage</a></code>

# Search

Types:

```python
from browserbase.types import SearchWebResponse
```

Methods:

- <code title="post /v1/search">client.search.<a href="./src/browserbase/resources/search.py">web</a>(\*\*<a href="src/browserbase/types/search_web_params.py">params</a>) -> <a href="./src/browserbase/types/search_web_response.py">SearchWebResponse</a></code>

# Secrets

Types:

```python
from browserbase.types import Secret, SecretsKeypair, SecretListResponse
```

Methods:

- <code title="post /v1/secrets">client.secrets.<a href="./src/browserbase/resources/secrets.py">create</a>(\*\*<a href="src/browserbase/types/secret_create_params.py">params</a>) -> <a href="./src/browserbase/types/secret.py">Secret</a></code>
- <code title="get /v1/secrets/{id}">client.secrets.<a href="./src/browserbase/resources/secrets.py">retrieve</a>(id) -> <a href="./src/browserbase/types/secret.py">Secret</a></code>
- <code title="patch /v1/secrets/{id}">client.secrets.<a href="./src/browserbase/resources/secrets.py">update</a>(id, \*\*<a href="src/browserbase/types/secret_update_params.py">params</a>) -> <a href="./src/browserbase/types/secret.py">Secret</a></code>
- <code title="get /v1/secrets">client.secrets.<a href="./src/browserbase/resources/secrets.py">list</a>(\*\*<a href="src/browserbase/types/secret_list_params.py">params</a>) -> <a href="./src/browserbase/types/secret_list_response.py">SecretListResponse</a></code>
- <code title="delete /v1/secrets/{id}">client.secrets.<a href="./src/browserbase/resources/secrets.py">delete</a>(id) -> None</code>
- <code title="get /v1/secrets/keypair">client.secrets.<a href="./src/browserbase/resources/secrets.py">get_public_key</a>() -> <a href="./src/browserbase/types/secrets_keypair.py">SecretsKeypair</a></code>

# StaticProxies

Types:

```python
from browserbase.types import StaticProxy, StaticProxyListResponse
```

Methods:

- <code title="get /v1/static-proxies">client.static_proxies.<a href="./src/browserbase/resources/static_proxies.py">list</a>(\*\*<a href="src/browserbase/types/static_proxy_list_params.py">params</a>) -> <a href="./src/browserbase/types/static_proxy_list_response.py">StaticProxyListResponse</a></code>

# Sessions

Types:

```python
from browserbase.types import (
    Session,
    SessionLiveURLs,
    SessionCreateResponse,
    SessionRetrieveResponse,
    SessionListResponse,
    SessionSetLabelsResponse,
)
```

Methods:

- <code title="post /v1/sessions">client.sessions.<a href="./src/browserbase/resources/sessions/sessions.py">create</a>(\*\*<a href="src/browserbase/types/session_create_params.py">params</a>) -> <a href="./src/browserbase/types/session_create_response.py">SessionCreateResponse</a></code>
- <code title="get /v1/sessions/{id}">client.sessions.<a href="./src/browserbase/resources/sessions/sessions.py">retrieve</a>(id, \*\*<a href="src/browserbase/types/session_retrieve_params.py">params</a>) -> <a href="./src/browserbase/types/session_retrieve_response.py">SessionRetrieveResponse</a></code>
- <code title="post /v1/sessions/{id}">client.sessions.<a href="./src/browserbase/resources/sessions/sessions.py">update</a>(id, \*\*<a href="src/browserbase/types/session_update_params.py">params</a>) -> <a href="./src/browserbase/types/session.py">Session</a></code>
- <code title="get /v1/sessions">client.sessions.<a href="./src/browserbase/resources/sessions/sessions.py">list</a>(\*\*<a href="src/browserbase/types/session_list_params.py">params</a>) -> <a href="./src/browserbase/types/session_list_response.py">SessionListResponse</a></code>
- <code title="get /v1/sessions/{id}/debug">client.sessions.<a href="./src/browserbase/resources/sessions/sessions.py">debug</a>(id, \*\*<a href="src/browserbase/types/session_debug_params.py">params</a>) -> <a href="./src/browserbase/types/session_live_urls.py">SessionLiveURLs</a></code>
- <code title="delete /v1/sessions/{id}/artifacts">client.sessions.<a href="./src/browserbase/resources/sessions/sessions.py">delete_artifacts</a>(id) -> None</code>
- <code title="put /v1/sessions/{id}/labels">client.sessions.<a href="./src/browserbase/resources/sessions/sessions.py">set_labels</a>(id, \*\*<a href="src/browserbase/types/session_set_labels_params.py">params</a>) -> <a href="./src/browserbase/types/session_set_labels_response.py">SessionSetLabelsResponse</a></code>

## Downloads

Methods:

- <code title="get /v1/sessions/{id}/downloads">client.sessions.downloads.<a href="./src/browserbase/resources/sessions/downloads.py">list</a>(id) -> BinaryAPIResponse</code>

## Logs

Types:

```python
from browserbase.types.sessions import SessionLog, LogListResponse
```

Methods:

- <code title="get /v1/sessions/{id}/logs">client.sessions.logs.<a href="./src/browserbase/resources/sessions/logs.py">list</a>(id) -> <a href="./src/browserbase/types/sessions/log_list_response.py">LogListResponse</a></code>

## Recording

Types:

```python
from browserbase.types.sessions import SessionRecording, RecordingRetrieveResponse
```

Methods:

- <code title="get /v1/sessions/{id}/recording">client.sessions.recording.<a href="./src/browserbase/resources/sessions/recording/recording.py">retrieve</a>(id) -> <a href="./src/browserbase/types/sessions/recording_retrieve_response.py">RecordingRetrieveResponse</a></code>

### Downloads

Types:

```python
from browserbase.types.sessions.recording import (
    RecordingDownload,
    DownloadCreateResponse,
    DownloadListResponse,
)
```

Methods:

- <code title="post /v1/sessions/{id}/recording/downloads">client.sessions.recording.downloads.<a href="./src/browserbase/resources/sessions/recording/downloads.py">create</a>(id) -> <a href="./src/browserbase/types/sessions/recording/download_create_response.py">DownloadCreateResponse</a></code>
- <code title="get /v1/sessions/{id}/recording/downloads">client.sessions.recording.downloads.<a href="./src/browserbase/resources/sessions/recording/downloads.py">list</a>(id) -> <a href="./src/browserbase/types/sessions/recording/download_list_response.py">DownloadListResponse</a></code>

## Uploads

Types:

```python
from browserbase.types.sessions import UploadCreateResponse
```

Methods:

- <code title="post /v1/sessions/{id}/uploads">client.sessions.uploads.<a href="./src/browserbase/resources/sessions/uploads.py">create</a>(id, \*\*<a href="src/browserbase/types/sessions/upload_create_params.py">params</a>) -> <a href="./src/browserbase/types/sessions/upload_create_response.py">UploadCreateResponse</a></code>

## Replays

Types:

```python
from browserbase.types.sessions import ReplayRetrieveResponse
```

Methods:

- <code title="get /v1/sessions/{id}/replays">client.sessions.replays.<a href="./src/browserbase/resources/sessions/replays.py">retrieve</a>(id) -> <a href="./src/browserbase/types/sessions/replay_retrieve_response.py">ReplayRetrieveResponse</a></code>
- <code title="get /v1/sessions/{id}/replays/{pageId}">client.sessions.replays.<a href="./src/browserbase/resources/sessions/replays.py">retrieve_page</a>(page_id, \*, id) -> BinaryAPIResponse</code>

# Agents

Types:

```python
from browserbase.types import (
    AgentCreateResponse,
    AgentRetrieveResponse,
    AgentUpdateResponse,
    AgentListResponse,
)
```

Methods:

- <code title="post /v1/agents">client.agents.<a href="./src/browserbase/resources/agents/agents.py">create</a>(\*\*<a href="src/browserbase/types/agent_create_params.py">params</a>) -> <a href="./src/browserbase/types/agent_create_response.py">AgentCreateResponse</a></code>
- <code title="get /v1/agents/{agentId}">client.agents.<a href="./src/browserbase/resources/agents/agents.py">retrieve</a>(agent_id) -> <a href="./src/browserbase/types/agent_retrieve_response.py">AgentRetrieveResponse</a></code>
- <code title="patch /v1/agents/{agentId}">client.agents.<a href="./src/browserbase/resources/agents/agents.py">update</a>(agent_id, \*\*<a href="src/browserbase/types/agent_update_params.py">params</a>) -> <a href="./src/browserbase/types/agent_update_response.py">AgentUpdateResponse</a></code>
- <code title="get /v1/agents">client.agents.<a href="./src/browserbase/resources/agents/agents.py">list</a>(\*\*<a href="src/browserbase/types/agent_list_params.py">params</a>) -> <a href="./src/browserbase/types/agent_list_response.py">AgentListResponse</a></code>
- <code title="delete /v1/agents/{agentId}">client.agents.<a href="./src/browserbase/resources/agents/agents.py">delete</a>(agent_id) -> None</code>

## Runs

Types:

```python
from browserbase.types.agents import (
    RunCreateResponse,
    RunRetrieveResponse,
    RunListResponse,
    RunListMessagesResponse,
)
```

Methods:

- <code title="post /v1/agents/runs">client.agents.runs.<a href="./src/browserbase/resources/agents/runs.py">create</a>(\*\*<a href="src/browserbase/types/agents/run_create_params.py">params</a>) -> <a href="./src/browserbase/types/agents/run_create_response.py">RunCreateResponse</a></code>
- <code title="get /v1/agents/runs/{runId}">client.agents.runs.<a href="./src/browserbase/resources/agents/runs.py">retrieve</a>(run_id) -> <a href="./src/browserbase/types/agents/run_retrieve_response.py">RunRetrieveResponse</a></code>
- <code title="get /v1/agents/runs">client.agents.runs.<a href="./src/browserbase/resources/agents/runs.py">list</a>(\*\*<a href="src/browserbase/types/agents/run_list_params.py">params</a>) -> <a href="./src/browserbase/types/agents/run_list_response.py">RunListResponse</a></code>
- <code title="get /v1/agents/runs/{runId}/messages">client.agents.runs.<a href="./src/browserbase/resources/agents/runs.py">list_messages</a>(run_id, \*\*<a href="src/browserbase/types/agents/run_list_messages_params.py">params</a>) -> <a href="./src/browserbase/types/agents/run_list_messages_response.py">RunListMessagesResponse</a></code>

# Webhooks

Types:

```python
from browserbase.types import (
    Webhook,
    WebhookCreateResponse,
    WebhookListResponse,
    WebhookRotateSecretResponse,
)
```

Methods:

- <code title="post /v1/webhooks">client.webhooks.<a href="./src/browserbase/resources/webhooks.py">create</a>(\*\*<a href="src/browserbase/types/webhook_create_params.py">params</a>) -> <a href="./src/browserbase/types/webhook_create_response.py">WebhookCreateResponse</a></code>
- <code title="get /v1/webhooks/{id}">client.webhooks.<a href="./src/browserbase/resources/webhooks.py">retrieve</a>(id) -> <a href="./src/browserbase/types/webhook.py">Webhook</a></code>
- <code title="patch /v1/webhooks/{id}">client.webhooks.<a href="./src/browserbase/resources/webhooks.py">update</a>(id, \*\*<a href="src/browserbase/types/webhook_update_params.py">params</a>) -> <a href="./src/browserbase/types/webhook.py">Webhook</a></code>
- <code title="get /v1/webhooks">client.webhooks.<a href="./src/browserbase/resources/webhooks.py">list</a>(\*\*<a href="src/browserbase/types/webhook_list_params.py">params</a>) -> <a href="./src/browserbase/types/webhook_list_response.py">WebhookListResponse</a></code>
- <code title="delete /v1/webhooks/{id}">client.webhooks.<a href="./src/browserbase/resources/webhooks.py">delete</a>(id) -> None</code>
- <code title="post /v1/webhooks/{id}/secret">client.webhooks.<a href="./src/browserbase/resources/webhooks.py">rotate_secret</a>(id, \*\*<a href="src/browserbase/types/webhook_rotate_secret_params.py">params</a>) -> <a href="./src/browserbase/types/webhook_rotate_secret_response.py">WebhookRotateSecretResponse</a></code>

# Emails

## Inboxes

Types:

```python
from browserbase.types.emails import Inbox, InboxListResponse
```

Methods:

- <code title="post /v1/emails/inboxes">client.emails.inboxes.<a href="./src/browserbase/resources/emails/inboxes/inboxes.py">create</a>(\*\*<a href="src/browserbase/types/emails/inbox_create_params.py">params</a>) -> <a href="./src/browserbase/types/emails/inbox.py">Inbox</a></code>
- <code title="get /v1/emails/inboxes/{id}">client.emails.inboxes.<a href="./src/browserbase/resources/emails/inboxes/inboxes.py">retrieve</a>(id) -> <a href="./src/browserbase/types/emails/inbox.py">Inbox</a></code>
- <code title="patch /v1/emails/inboxes/{id}">client.emails.inboxes.<a href="./src/browserbase/resources/emails/inboxes/inboxes.py">update</a>(id, \*\*<a href="src/browserbase/types/emails/inbox_update_params.py">params</a>) -> <a href="./src/browserbase/types/emails/inbox.py">Inbox</a></code>
- <code title="get /v1/emails/inboxes">client.emails.inboxes.<a href="./src/browserbase/resources/emails/inboxes/inboxes.py">list</a>(\*\*<a href="src/browserbase/types/emails/inbox_list_params.py">params</a>) -> <a href="./src/browserbase/types/emails/inbox_list_response.py">InboxListResponse</a></code>
- <code title="delete /v1/emails/inboxes/{id}">client.emails.inboxes.<a href="./src/browserbase/resources/emails/inboxes/inboxes.py">delete</a>(id) -> None</code>

### Messages

Types:

```python
from browserbase.types.emails.inboxes import InboxMessage, MessageListResponse
```

Methods:

- <code title="get /v1/emails/inboxes/{id}/messages">client.emails.inboxes.messages.<a href="./src/browserbase/resources/emails/inboxes/messages.py">list</a>(id, \*\*<a href="src/browserbase/types/emails/inboxes/message_list_params.py">params</a>) -> <a href="./src/browserbase/types/emails/inboxes/message_list_response.py">MessageListResponse</a></code>

## Domains

Types:

```python
from browserbase.types.emails import EmailDomain, ListedEmailDomain, DomainListResponse
```

Methods:

- <code title="post /v1/emails/domains">client.emails.domains.<a href="./src/browserbase/resources/emails/domains.py">create</a>(\*\*<a href="src/browserbase/types/emails/domain_create_params.py">params</a>) -> <a href="./src/browserbase/types/emails/email_domain.py">EmailDomain</a></code>
- <code title="get /v1/emails/domains/{id}">client.emails.domains.<a href="./src/browserbase/resources/emails/domains.py">retrieve</a>(id) -> <a href="./src/browserbase/types/emails/email_domain.py">EmailDomain</a></code>
- <code title="get /v1/emails/domains">client.emails.domains.<a href="./src/browserbase/resources/emails/domains.py">list</a>(\*\*<a href="src/browserbase/types/emails/domain_list_params.py">params</a>) -> <a href="./src/browserbase/types/emails/domain_list_response.py">DomainListResponse</a></code>
- <code title="delete /v1/emails/domains/{id}">client.emails.domains.<a href="./src/browserbase/resources/emails/domains.py">delete</a>(id) -> None</code>
- <code title="post /v1/emails/domains/{id}/verify">client.emails.domains.<a href="./src/browserbase/resources/emails/domains.py">verify</a>(id) -> <a href="./src/browserbase/types/emails/email_domain.py">EmailDomain</a></code>

# NavigationPolicies

Types:

```python
from browserbase.types import NavigationPolicy, NavigationPolicyListResponse
```

Methods:

- <code title="post /v1/navigation-policies">client.navigation_policies.<a href="./src/browserbase/resources/navigation_policies.py">create</a>(\*\*<a href="src/browserbase/types/navigation_policy_create_params.py">params</a>) -> <a href="./src/browserbase/types/navigation_policy.py">NavigationPolicy</a></code>
- <code title="get /v1/navigation-policies/{id}">client.navigation_policies.<a href="./src/browserbase/resources/navigation_policies.py">retrieve</a>(id) -> <a href="./src/browserbase/types/navigation_policy.py">NavigationPolicy</a></code>
- <code title="patch /v1/navigation-policies/{id}">client.navigation_policies.<a href="./src/browserbase/resources/navigation_policies.py">update</a>(id, \*\*<a href="src/browserbase/types/navigation_policy_update_params.py">params</a>) -> <a href="./src/browserbase/types/navigation_policy.py">NavigationPolicy</a></code>
- <code title="get /v1/navigation-policies">client.navigation_policies.<a href="./src/browserbase/resources/navigation_policies.py">list</a>() -> <a href="./src/browserbase/types/navigation_policy_list_response.py">NavigationPolicyListResponse</a></code>
- <code title="delete /v1/navigation-policies/{id}">client.navigation_policies.<a href="./src/browserbase/resources/navigation_policies.py">delete</a>(id) -> None</code>
- <code title="get /v1/navigation-policies/{id}/versions/{version}">client.navigation_policies.<a href="./src/browserbase/resources/navigation_policies.py">retrieve_version</a>(version, \*, id) -> <a href="./src/browserbase/types/navigation_policy.py">NavigationPolicy</a></code>
