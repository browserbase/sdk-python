# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Literal

import httpx

from .logs import (
    LogsResource,
    AsyncLogsResource,
    LogsResourceWithRawResponse,
    AsyncLogsResourceWithRawResponse,
    LogsResourceWithStreamingResponse,
    AsyncLogsResourceWithStreamingResponse,
)
from ...types import (
    session_list_params,
    session_debug_params,
    session_create_params,
    session_update_params,
    session_retrieve_params,
    session_set_labels_params,
)
from .replays import (
    ReplaysResource,
    AsyncReplaysResource,
    ReplaysResourceWithRawResponse,
    AsyncReplaysResourceWithRawResponse,
    ReplaysResourceWithStreamingResponse,
    AsyncReplaysResourceWithStreamingResponse,
)
from .uploads import (
    UploadsResource,
    AsyncUploadsResource,
    UploadsResourceWithRawResponse,
    AsyncUploadsResourceWithRawResponse,
    UploadsResourceWithStreamingResponse,
    AsyncUploadsResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from .downloads import (
    DownloadsResource,
    AsyncDownloadsResource,
    DownloadsResourceWithRawResponse,
    AsyncDownloadsResourceWithRawResponse,
    DownloadsResourceWithStreamingResponse,
    AsyncDownloadsResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.session import Session
from .recording.recording import (
    RecordingResource,
    AsyncRecordingResource,
    RecordingResourceWithRawResponse,
    AsyncRecordingResourceWithRawResponse,
    RecordingResourceWithStreamingResponse,
    AsyncRecordingResourceWithStreamingResponse,
)
from ...types.session_live_urls import SessionLiveURLs
from ...types.session_list_response import SessionListResponse
from ...types.session_create_response import SessionCreateResponse
from ...types.session_retrieve_response import SessionRetrieveResponse
from ...types.session_set_labels_response import SessionSetLabelsResponse

__all__ = ["SessionsResource", "AsyncSessionsResource"]


class SessionsResource(SyncAPIResource):
    @cached_property
    def downloads(self) -> DownloadsResource:
        return DownloadsResource(self._client)

    @cached_property
    def logs(self) -> LogsResource:
        return LogsResource(self._client)

    @cached_property
    def recording(self) -> RecordingResource:
        return RecordingResource(self._client)

    @cached_property
    def uploads(self) -> UploadsResource:
        return UploadsResource(self._client)

    @cached_property
    def replays(self) -> ReplaysResource:
        return ReplaysResource(self._client)

    @cached_property
    def with_raw_response(self) -> SessionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/browserbase/sdk-python#accessing-raw-response-data-eg-headers
        """
        return SessionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SessionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/browserbase/sdk-python#with_streaming_response
        """
        return SessionsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        browser_settings: session_create_params.BrowserSettings | Omit = omit,
        extension_id: str | Omit = omit,
        keep_alive: bool | Omit = omit,
        labels: SequenceNotStr[str] | Omit = omit,
        project_id: str | Omit = omit,
        proxies: Union[Iterable[session_create_params.ProxiesUnionMember0], bool] | Omit = omit,
        proxy_settings: session_create_params.ProxySettings | Omit = omit,
        region: Literal["us-west-2", "us-east-1", "eu-central-1", "ap-southeast-1"] | Omit = omit,
        stagehand: session_create_params.Stagehand | Omit = omit,
        api_timeout: int | Omit = omit,
        user_metadata: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionCreateResponse:
        """Create a Session

        Args:
          extension_id: The uploaded Extension ID.

        See
              [Upload Extension](/reference/api/upload-an-extension).

          keep_alive: Set to true to keep the session alive even after disconnections. Available on
              the Hobby Plan and above.

          labels: Label names to assign after creation. Creates missing labels automatically.
              Assignment is best-effort and does not delay or fail session creation.

          project_id: The Project ID. Can be found in
              [Settings](https://www.browserbase.com/settings). Optional - if not provided,
              the project will be inferred from the API key.

          proxies: Proxy configuration. Can be true for default proxy, or an array of proxy
              configurations.

          proxy_settings: Supplementary proxy settings. Optional.

          region: The region where the Session should run.

          stagehand: Set to true to load the browser extension the Stagehand SDK uses, provided by
              Browserbase, into the session. A Stagehand client can pass an object with its
              details instead, which also loads it.

          api_timeout: Duration in seconds after which the session will automatically end. Defaults to
              the Project's `defaultTimeout`. Minimum 60 seconds, maximum 21600 seconds (6
              hours).

          user_metadata: Arbitrary user metadata to attach to the session. To learn more about user
              metadata, see [User Metadata](/features/sessions#user-metadata).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/sessions",
            body=maybe_transform(
                {
                    "browser_settings": browser_settings,
                    "extension_id": extension_id,
                    "keep_alive": keep_alive,
                    "labels": labels,
                    "project_id": project_id,
                    "proxies": proxies,
                    "proxy_settings": proxy_settings,
                    "region": region,
                    "stagehand": stagehand,
                    "api_timeout": api_timeout,
                    "user_metadata": user_metadata,
                },
                session_create_params.SessionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SessionCreateResponse,
        )

    def retrieve(
        self,
        id: str,
        *,
        include_labels: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionRetrieveResponse:
        """
        Get a Session

        Args:
          include_labels: Include the session's label IDs and current names.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/v1/sessions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"include_labels": include_labels}, session_retrieve_params.SessionRetrieveParams
                ),
            ),
            cast_to=SessionRetrieveResponse,
        )

    def update(
        self,
        id: str,
        *,
        status: Literal["REQUEST_RELEASE"],
        project_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Session:
        """
        Update a Session

        Args:
          status: Set to `REQUEST_RELEASE` to request that the session complete. Use before
              session's timeout to avoid additional charges.

          project_id: The Project ID. Can be found in
              [Settings](https://www.browserbase.com/settings). Optional - if not provided,
              the project will be inferred from the API key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._post(
            path_template("/v1/sessions/{id}", id=id),
            body=maybe_transform(
                {
                    "status": status,
                    "project_id": project_id,
                },
                session_update_params.SessionUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Session,
        )

    def list(
        self,
        *,
        q: str | Omit = omit,
        status: Literal["PENDING", "RUNNING", "ERROR", "TIMED_OUT", "COMPLETED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionListResponse:
        """List Sessions

        Args:
          q: Query sessions by user metadata.

        See
              [Querying Sessions by User Metadata](/features/sessions#querying-sessions-by-user-metadata)
              for the schema of this query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/sessions",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "q": q,
                        "status": status,
                    },
                    session_list_params.SessionListParams,
                ),
            ),
            cast_to=SessionListResponse,
        )

    def debug(
        self,
        id: str,
        *,
        expires_in: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionLiveURLs:
        """
        Session Live URLs

        Args:
          expires_in: Time-to-live of the generated live view URLs, in seconds. If omitted, the URLs
              expire with the session, up to a maximum of 21600 seconds (6 hours).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._get(
            path_template("/v1/sessions/{id}/debug", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"expires_in": expires_in}, session_debug_params.SessionDebugParams),
            ),
            cast_to=SessionLiveURLs,
        )

    def delete_artifacts(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Permanently delete Browserbase-managed S3 session logs, recordings, and CDP logs
        for an ended session. Repeating the request is safe, including after a partial
        failure.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v1/sessions/{id}/artifacts", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def set_labels(
        self,
        id: str,
        *,
        labels: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionSetLabelsResponse:
        """Atomically replace a session's labels.

        Returns the response after the assignment
        commits.

        Args:
          labels: Complete replacement set of label names. Empty clears assignments; missing names
              create labels.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return self._put(
            path_template("/v1/sessions/{id}/labels", id=id),
            body=maybe_transform({"labels": labels}, session_set_labels_params.SessionSetLabelsParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SessionSetLabelsResponse,
        )


class AsyncSessionsResource(AsyncAPIResource):
    @cached_property
    def downloads(self) -> AsyncDownloadsResource:
        return AsyncDownloadsResource(self._client)

    @cached_property
    def logs(self) -> AsyncLogsResource:
        return AsyncLogsResource(self._client)

    @cached_property
    def recording(self) -> AsyncRecordingResource:
        return AsyncRecordingResource(self._client)

    @cached_property
    def uploads(self) -> AsyncUploadsResource:
        return AsyncUploadsResource(self._client)

    @cached_property
    def replays(self) -> AsyncReplaysResource:
        return AsyncReplaysResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncSessionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/browserbase/sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSessionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSessionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/browserbase/sdk-python#with_streaming_response
        """
        return AsyncSessionsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        browser_settings: session_create_params.BrowserSettings | Omit = omit,
        extension_id: str | Omit = omit,
        keep_alive: bool | Omit = omit,
        labels: SequenceNotStr[str] | Omit = omit,
        project_id: str | Omit = omit,
        proxies: Union[Iterable[session_create_params.ProxiesUnionMember0], bool] | Omit = omit,
        proxy_settings: session_create_params.ProxySettings | Omit = omit,
        region: Literal["us-west-2", "us-east-1", "eu-central-1", "ap-southeast-1"] | Omit = omit,
        stagehand: session_create_params.Stagehand | Omit = omit,
        api_timeout: int | Omit = omit,
        user_metadata: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionCreateResponse:
        """Create a Session

        Args:
          extension_id: The uploaded Extension ID.

        See
              [Upload Extension](/reference/api/upload-an-extension).

          keep_alive: Set to true to keep the session alive even after disconnections. Available on
              the Hobby Plan and above.

          labels: Label names to assign after creation. Creates missing labels automatically.
              Assignment is best-effort and does not delay or fail session creation.

          project_id: The Project ID. Can be found in
              [Settings](https://www.browserbase.com/settings). Optional - if not provided,
              the project will be inferred from the API key.

          proxies: Proxy configuration. Can be true for default proxy, or an array of proxy
              configurations.

          proxy_settings: Supplementary proxy settings. Optional.

          region: The region where the Session should run.

          stagehand: Set to true to load the browser extension the Stagehand SDK uses, provided by
              Browserbase, into the session. A Stagehand client can pass an object with its
              details instead, which also loads it.

          api_timeout: Duration in seconds after which the session will automatically end. Defaults to
              the Project's `defaultTimeout`. Minimum 60 seconds, maximum 21600 seconds (6
              hours).

          user_metadata: Arbitrary user metadata to attach to the session. To learn more about user
              metadata, see [User Metadata](/features/sessions#user-metadata).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/sessions",
            body=await async_maybe_transform(
                {
                    "browser_settings": browser_settings,
                    "extension_id": extension_id,
                    "keep_alive": keep_alive,
                    "labels": labels,
                    "project_id": project_id,
                    "proxies": proxies,
                    "proxy_settings": proxy_settings,
                    "region": region,
                    "stagehand": stagehand,
                    "api_timeout": api_timeout,
                    "user_metadata": user_metadata,
                },
                session_create_params.SessionCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SessionCreateResponse,
        )

    async def retrieve(
        self,
        id: str,
        *,
        include_labels: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionRetrieveResponse:
        """
        Get a Session

        Args:
          include_labels: Include the session's label IDs and current names.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/v1/sessions/{id}", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"include_labels": include_labels}, session_retrieve_params.SessionRetrieveParams
                ),
            ),
            cast_to=SessionRetrieveResponse,
        )

    async def update(
        self,
        id: str,
        *,
        status: Literal["REQUEST_RELEASE"],
        project_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Session:
        """
        Update a Session

        Args:
          status: Set to `REQUEST_RELEASE` to request that the session complete. Use before
              session's timeout to avoid additional charges.

          project_id: The Project ID. Can be found in
              [Settings](https://www.browserbase.com/settings). Optional - if not provided,
              the project will be inferred from the API key.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._post(
            path_template("/v1/sessions/{id}", id=id),
            body=await async_maybe_transform(
                {
                    "status": status,
                    "project_id": project_id,
                },
                session_update_params.SessionUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Session,
        )

    async def list(
        self,
        *,
        q: str | Omit = omit,
        status: Literal["PENDING", "RUNNING", "ERROR", "TIMED_OUT", "COMPLETED"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionListResponse:
        """List Sessions

        Args:
          q: Query sessions by user metadata.

        See
              [Querying Sessions by User Metadata](/features/sessions#querying-sessions-by-user-metadata)
              for the schema of this query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/sessions",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "q": q,
                        "status": status,
                    },
                    session_list_params.SessionListParams,
                ),
            ),
            cast_to=SessionListResponse,
        )

    async def debug(
        self,
        id: str,
        *,
        expires_in: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionLiveURLs:
        """
        Session Live URLs

        Args:
          expires_in: Time-to-live of the generated live view URLs, in seconds. If omitted, the URLs
              expire with the session, up to a maximum of 21600 seconds (6 hours).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._get(
            path_template("/v1/sessions/{id}/debug", id=id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"expires_in": expires_in}, session_debug_params.SessionDebugParams),
            ),
            cast_to=SessionLiveURLs,
        )

    async def delete_artifacts(
        self,
        id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Permanently delete Browserbase-managed S3 session logs, recordings, and CDP logs
        for an ended session. Repeating the request is safe, including after a partial
        failure.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v1/sessions/{id}/artifacts", id=id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def set_labels(
        self,
        id: str,
        *,
        labels: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SessionSetLabelsResponse:
        """Atomically replace a session's labels.

        Returns the response after the assignment
        commits.

        Args:
          labels: Complete replacement set of label names. Empty clears assignments; missing names
              create labels.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not id:
            raise ValueError(f"Expected a non-empty value for `id` but received {id!r}")
        return await self._put(
            path_template("/v1/sessions/{id}/labels", id=id),
            body=await async_maybe_transform({"labels": labels}, session_set_labels_params.SessionSetLabelsParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SessionSetLabelsResponse,
        )


class SessionsResourceWithRawResponse:
    def __init__(self, sessions: SessionsResource) -> None:
        self._sessions = sessions

        self.create = to_raw_response_wrapper(
            sessions.create,
        )
        self.retrieve = to_raw_response_wrapper(
            sessions.retrieve,
        )
        self.update = to_raw_response_wrapper(
            sessions.update,
        )
        self.list = to_raw_response_wrapper(
            sessions.list,
        )
        self.debug = to_raw_response_wrapper(
            sessions.debug,
        )
        self.delete_artifacts = to_raw_response_wrapper(
            sessions.delete_artifacts,
        )
        self.set_labels = to_raw_response_wrapper(
            sessions.set_labels,
        )

    @cached_property
    def downloads(self) -> DownloadsResourceWithRawResponse:
        return DownloadsResourceWithRawResponse(self._sessions.downloads)

    @cached_property
    def logs(self) -> LogsResourceWithRawResponse:
        return LogsResourceWithRawResponse(self._sessions.logs)

    @cached_property
    def recording(self) -> RecordingResourceWithRawResponse:
        return RecordingResourceWithRawResponse(self._sessions.recording)

    @cached_property
    def uploads(self) -> UploadsResourceWithRawResponse:
        return UploadsResourceWithRawResponse(self._sessions.uploads)

    @cached_property
    def replays(self) -> ReplaysResourceWithRawResponse:
        return ReplaysResourceWithRawResponse(self._sessions.replays)


class AsyncSessionsResourceWithRawResponse:
    def __init__(self, sessions: AsyncSessionsResource) -> None:
        self._sessions = sessions

        self.create = async_to_raw_response_wrapper(
            sessions.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            sessions.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            sessions.update,
        )
        self.list = async_to_raw_response_wrapper(
            sessions.list,
        )
        self.debug = async_to_raw_response_wrapper(
            sessions.debug,
        )
        self.delete_artifacts = async_to_raw_response_wrapper(
            sessions.delete_artifacts,
        )
        self.set_labels = async_to_raw_response_wrapper(
            sessions.set_labels,
        )

    @cached_property
    def downloads(self) -> AsyncDownloadsResourceWithRawResponse:
        return AsyncDownloadsResourceWithRawResponse(self._sessions.downloads)

    @cached_property
    def logs(self) -> AsyncLogsResourceWithRawResponse:
        return AsyncLogsResourceWithRawResponse(self._sessions.logs)

    @cached_property
    def recording(self) -> AsyncRecordingResourceWithRawResponse:
        return AsyncRecordingResourceWithRawResponse(self._sessions.recording)

    @cached_property
    def uploads(self) -> AsyncUploadsResourceWithRawResponse:
        return AsyncUploadsResourceWithRawResponse(self._sessions.uploads)

    @cached_property
    def replays(self) -> AsyncReplaysResourceWithRawResponse:
        return AsyncReplaysResourceWithRawResponse(self._sessions.replays)


class SessionsResourceWithStreamingResponse:
    def __init__(self, sessions: SessionsResource) -> None:
        self._sessions = sessions

        self.create = to_streamed_response_wrapper(
            sessions.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            sessions.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            sessions.update,
        )
        self.list = to_streamed_response_wrapper(
            sessions.list,
        )
        self.debug = to_streamed_response_wrapper(
            sessions.debug,
        )
        self.delete_artifacts = to_streamed_response_wrapper(
            sessions.delete_artifacts,
        )
        self.set_labels = to_streamed_response_wrapper(
            sessions.set_labels,
        )

    @cached_property
    def downloads(self) -> DownloadsResourceWithStreamingResponse:
        return DownloadsResourceWithStreamingResponse(self._sessions.downloads)

    @cached_property
    def logs(self) -> LogsResourceWithStreamingResponse:
        return LogsResourceWithStreamingResponse(self._sessions.logs)

    @cached_property
    def recording(self) -> RecordingResourceWithStreamingResponse:
        return RecordingResourceWithStreamingResponse(self._sessions.recording)

    @cached_property
    def uploads(self) -> UploadsResourceWithStreamingResponse:
        return UploadsResourceWithStreamingResponse(self._sessions.uploads)

    @cached_property
    def replays(self) -> ReplaysResourceWithStreamingResponse:
        return ReplaysResourceWithStreamingResponse(self._sessions.replays)


class AsyncSessionsResourceWithStreamingResponse:
    def __init__(self, sessions: AsyncSessionsResource) -> None:
        self._sessions = sessions

        self.create = async_to_streamed_response_wrapper(
            sessions.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            sessions.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            sessions.update,
        )
        self.list = async_to_streamed_response_wrapper(
            sessions.list,
        )
        self.debug = async_to_streamed_response_wrapper(
            sessions.debug,
        )
        self.delete_artifacts = async_to_streamed_response_wrapper(
            sessions.delete_artifacts,
        )
        self.set_labels = async_to_streamed_response_wrapper(
            sessions.set_labels,
        )

    @cached_property
    def downloads(self) -> AsyncDownloadsResourceWithStreamingResponse:
        return AsyncDownloadsResourceWithStreamingResponse(self._sessions.downloads)

    @cached_property
    def logs(self) -> AsyncLogsResourceWithStreamingResponse:
        return AsyncLogsResourceWithStreamingResponse(self._sessions.logs)

    @cached_property
    def recording(self) -> AsyncRecordingResourceWithStreamingResponse:
        return AsyncRecordingResourceWithStreamingResponse(self._sessions.recording)

    @cached_property
    def uploads(self) -> AsyncUploadsResourceWithStreamingResponse:
        return AsyncUploadsResourceWithStreamingResponse(self._sessions.uploads)

    @cached_property
    def replays(self) -> AsyncReplaysResourceWithStreamingResponse:
        return AsyncReplaysResourceWithStreamingResponse(self._sessions.replays)
