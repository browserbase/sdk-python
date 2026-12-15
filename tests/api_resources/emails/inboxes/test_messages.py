# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from browserbase import Browserbase, AsyncBrowserbase
from tests.utils import assert_matches_type
from browserbase._utils import parse_datetime
from browserbase.types.emails.inboxes import MessageListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMessages:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Browserbase) -> None:
        message = client.emails.inboxes.messages.list(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert_matches_type(MessageListResponse, message, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Browserbase) -> None:
        message = client.emails.inboxes.messages.list(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
            cursor="x",
            limit=1,
            stored_after=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(MessageListResponse, message, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Browserbase) -> None:
        response = client.emails.inboxes.messages.with_raw_response.list(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        message = response.parse()
        assert_matches_type(MessageListResponse, message, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Browserbase) -> None:
        with client.emails.inboxes.messages.with_streaming_response.list(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            message = response.parse()
            assert_matches_type(MessageListResponse, message, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.emails.inboxes.messages.with_raw_response.list(
                id="",
            )


class TestAsyncMessages:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncBrowserbase) -> None:
        message = await async_client.emails.inboxes.messages.list(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert_matches_type(MessageListResponse, message, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        message = await async_client.emails.inboxes.messages.list(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
            cursor="x",
            limit=1,
            stored_after=parse_datetime("2019-12-27T18:11:19.117Z"),
        )
        assert_matches_type(MessageListResponse, message, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.inboxes.messages.with_raw_response.list(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        message = await response.parse()
        assert_matches_type(MessageListResponse, message, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.inboxes.messages.with_streaming_response.list(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            message = await response.parse()
            assert_matches_type(MessageListResponse, message, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.emails.inboxes.messages.with_raw_response.list(
                id="",
            )
