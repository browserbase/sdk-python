# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from browserbase import Browserbase, AsyncBrowserbase
from tests.utils import assert_matches_type
from browserbase.types import (
    Session,
    SessionLiveURLs,
    SessionListResponse,
    SessionCreateResponse,
    SessionRetrieveResponse,
    SessionSetLabelsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestSessions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Browserbase) -> None:
        session = client.sessions.create()
        assert_matches_type(SessionCreateResponse, session, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Browserbase) -> None:
        session = client.sessions.create(
            browser_settings={
                "advanced_stealth": True,
                "allowed_domains": ["string"],
                "block_ads": True,
                "captcha_image_selector": "captchaImageSelector",
                "captcha_input_selector": "captchaInputSelector",
                "context": {
                    "id": "id",
                    "persist": True,
                },
                "extension_id": "extensionId",
                "ignore_certificate_errors": True,
                "log_session": True,
                "os": "windows",
                "record_session": True,
                "risk_policy_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "size": "regular",
                "solve_captchas": True,
                "verified": True,
                "viewport": {
                    "height": 0,
                    "width": 0,
                },
            },
            extension_id="extensionId",
            keep_alive=True,
            labels=["string"],
            project_id="projectId",
            proxies=[
                {
                    "type": "browserbase",
                    "domain_pattern": "domainPattern",
                    "geolocation": {
                        "country": "se",
                        "city": "city",
                        "state": "se",
                    },
                    "proxy_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                }
            ],
            proxy_settings={"ca_certificates": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"]},
            region="us-west-2",
            stagehand={
                "client_info": {
                    "name": "x",
                    "version": "x",
                },
                "extension_fingerprint": "ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a03cc25beb6c28aa0aaa316be",
                "protocol_version": "869.6101.6934",
            },
            api_timeout=60,
            user_metadata={"foo": "bar"},
        )
        assert_matches_type(SessionCreateResponse, session, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Browserbase) -> None:
        response = client.sessions.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert_matches_type(SessionCreateResponse, session, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Browserbase) -> None:
        with client.sessions.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert_matches_type(SessionCreateResponse, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Browserbase) -> None:
        session = client.sessions.retrieve(
            id="id",
        )
        assert_matches_type(SessionRetrieveResponse, session, path=["response"])

    @parametrize
    def test_method_retrieve_with_all_params(self, client: Browserbase) -> None:
        session = client.sessions.retrieve(
            id="id",
            include_labels=True,
        )
        assert_matches_type(SessionRetrieveResponse, session, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Browserbase) -> None:
        response = client.sessions.with_raw_response.retrieve(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert_matches_type(SessionRetrieveResponse, session, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Browserbase) -> None:
        with client.sessions.with_streaming_response.retrieve(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert_matches_type(SessionRetrieveResponse, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.sessions.with_raw_response.retrieve(
                id="",
            )

    @parametrize
    def test_method_update(self, client: Browserbase) -> None:
        session = client.sessions.update(
            id="id",
            status="REQUEST_RELEASE",
        )
        assert_matches_type(Session, session, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Browserbase) -> None:
        session = client.sessions.update(
            id="id",
            status="REQUEST_RELEASE",
            project_id="projectId",
        )
        assert_matches_type(Session, session, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Browserbase) -> None:
        response = client.sessions.with_raw_response.update(
            id="id",
            status="REQUEST_RELEASE",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert_matches_type(Session, session, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Browserbase) -> None:
        with client.sessions.with_streaming_response.update(
            id="id",
            status="REQUEST_RELEASE",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert_matches_type(Session, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.sessions.with_raw_response.update(
                id="",
                status="REQUEST_RELEASE",
            )

    @parametrize
    def test_method_list(self, client: Browserbase) -> None:
        session = client.sessions.list()
        assert_matches_type(SessionListResponse, session, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Browserbase) -> None:
        session = client.sessions.list(
            q="q",
            status="PENDING",
        )
        assert_matches_type(SessionListResponse, session, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Browserbase) -> None:
        response = client.sessions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert_matches_type(SessionListResponse, session, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Browserbase) -> None:
        with client.sessions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert_matches_type(SessionListResponse, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_debug(self, client: Browserbase) -> None:
        session = client.sessions.debug(
            id="id",
        )
        assert_matches_type(SessionLiveURLs, session, path=["response"])

    @parametrize
    def test_method_debug_with_all_params(self, client: Browserbase) -> None:
        session = client.sessions.debug(
            id="id",
            expires_in=60,
        )
        assert_matches_type(SessionLiveURLs, session, path=["response"])

    @parametrize
    def test_raw_response_debug(self, client: Browserbase) -> None:
        response = client.sessions.with_raw_response.debug(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert_matches_type(SessionLiveURLs, session, path=["response"])

    @parametrize
    def test_streaming_response_debug(self, client: Browserbase) -> None:
        with client.sessions.with_streaming_response.debug(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert_matches_type(SessionLiveURLs, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_debug(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.sessions.with_raw_response.debug(
                id="",
            )

    @parametrize
    def test_method_delete_artifacts(self, client: Browserbase) -> None:
        session = client.sessions.delete_artifacts(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert session is None

    @parametrize
    def test_raw_response_delete_artifacts(self, client: Browserbase) -> None:
        response = client.sessions.with_raw_response.delete_artifacts(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert session is None

    @parametrize
    def test_streaming_response_delete_artifacts(self, client: Browserbase) -> None:
        with client.sessions.with_streaming_response.delete_artifacts(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete_artifacts(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.sessions.with_raw_response.delete_artifacts(
                "",
            )

    @parametrize
    def test_method_set_labels(self, client: Browserbase) -> None:
        session = client.sessions.set_labels(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            labels=["string"],
        )
        assert_matches_type(SessionSetLabelsResponse, session, path=["response"])

    @parametrize
    def test_raw_response_set_labels(self, client: Browserbase) -> None:
        response = client.sessions.with_raw_response.set_labels(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            labels=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = response.parse()
        assert_matches_type(SessionSetLabelsResponse, session, path=["response"])

    @parametrize
    def test_streaming_response_set_labels(self, client: Browserbase) -> None:
        with client.sessions.with_streaming_response.set_labels(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            labels=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = response.parse()
            assert_matches_type(SessionSetLabelsResponse, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_set_labels(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.sessions.with_raw_response.set_labels(
                id="",
                labels=["string"],
            )


class TestAsyncSessions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.create()
        assert_matches_type(SessionCreateResponse, session, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.create(
            browser_settings={
                "advanced_stealth": True,
                "allowed_domains": ["string"],
                "block_ads": True,
                "captcha_image_selector": "captchaImageSelector",
                "captcha_input_selector": "captchaInputSelector",
                "context": {
                    "id": "id",
                    "persist": True,
                },
                "extension_id": "extensionId",
                "ignore_certificate_errors": True,
                "log_session": True,
                "os": "windows",
                "record_session": True,
                "risk_policy_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "size": "regular",
                "solve_captchas": True,
                "verified": True,
                "viewport": {
                    "height": 0,
                    "width": 0,
                },
            },
            extension_id="extensionId",
            keep_alive=True,
            labels=["string"],
            project_id="projectId",
            proxies=[
                {
                    "type": "browserbase",
                    "domain_pattern": "domainPattern",
                    "geolocation": {
                        "country": "se",
                        "city": "city",
                        "state": "se",
                    },
                    "proxy_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                }
            ],
            proxy_settings={"ca_certificates": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"]},
            region="us-west-2",
            stagehand={
                "client_info": {
                    "name": "x",
                    "version": "x",
                },
                "extension_fingerprint": "ecc2efdd09bd231a9ad9bd2aada37aa7ccc3d38a03cc25beb6c28aa0aaa316be",
                "protocol_version": "869.6101.6934",
            },
            api_timeout=60,
            user_metadata={"foo": "bar"},
        )
        assert_matches_type(SessionCreateResponse, session, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.sessions.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert_matches_type(SessionCreateResponse, session, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.sessions.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert_matches_type(SessionCreateResponse, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.retrieve(
            id="id",
        )
        assert_matches_type(SessionRetrieveResponse, session, path=["response"])

    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.retrieve(
            id="id",
            include_labels=True,
        )
        assert_matches_type(SessionRetrieveResponse, session, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.sessions.with_raw_response.retrieve(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert_matches_type(SessionRetrieveResponse, session, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.sessions.with_streaming_response.retrieve(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert_matches_type(SessionRetrieveResponse, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.sessions.with_raw_response.retrieve(
                id="",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.update(
            id="id",
            status="REQUEST_RELEASE",
        )
        assert_matches_type(Session, session, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.update(
            id="id",
            status="REQUEST_RELEASE",
            project_id="projectId",
        )
        assert_matches_type(Session, session, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.sessions.with_raw_response.update(
            id="id",
            status="REQUEST_RELEASE",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert_matches_type(Session, session, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.sessions.with_streaming_response.update(
            id="id",
            status="REQUEST_RELEASE",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert_matches_type(Session, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.sessions.with_raw_response.update(
                id="",
                status="REQUEST_RELEASE",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.list()
        assert_matches_type(SessionListResponse, session, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.list(
            q="q",
            status="PENDING",
        )
        assert_matches_type(SessionListResponse, session, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.sessions.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert_matches_type(SessionListResponse, session, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.sessions.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert_matches_type(SessionListResponse, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_debug(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.debug(
            id="id",
        )
        assert_matches_type(SessionLiveURLs, session, path=["response"])

    @parametrize
    async def test_method_debug_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.debug(
            id="id",
            expires_in=60,
        )
        assert_matches_type(SessionLiveURLs, session, path=["response"])

    @parametrize
    async def test_raw_response_debug(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.sessions.with_raw_response.debug(
            id="id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert_matches_type(SessionLiveURLs, session, path=["response"])

    @parametrize
    async def test_streaming_response_debug(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.sessions.with_streaming_response.debug(
            id="id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert_matches_type(SessionLiveURLs, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_debug(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.sessions.with_raw_response.debug(
                id="",
            )

    @parametrize
    async def test_method_delete_artifacts(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.delete_artifacts(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert session is None

    @parametrize
    async def test_raw_response_delete_artifacts(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.sessions.with_raw_response.delete_artifacts(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert session is None

    @parametrize
    async def test_streaming_response_delete_artifacts(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.sessions.with_streaming_response.delete_artifacts(
            "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert session is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete_artifacts(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.sessions.with_raw_response.delete_artifacts(
                "",
            )

    @parametrize
    async def test_method_set_labels(self, async_client: AsyncBrowserbase) -> None:
        session = await async_client.sessions.set_labels(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            labels=["string"],
        )
        assert_matches_type(SessionSetLabelsResponse, session, path=["response"])

    @parametrize
    async def test_raw_response_set_labels(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.sessions.with_raw_response.set_labels(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            labels=["string"],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        session = await response.parse()
        assert_matches_type(SessionSetLabelsResponse, session, path=["response"])

    @parametrize
    async def test_streaming_response_set_labels(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.sessions.with_streaming_response.set_labels(
            id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            labels=["string"],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            session = await response.parse()
            assert_matches_type(SessionSetLabelsResponse, session, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_set_labels(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.sessions.with_raw_response.set_labels(
                id="",
                labels=["string"],
            )
