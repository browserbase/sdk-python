# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from browserbase import Browserbase, AsyncBrowserbase
from tests.utils import assert_matches_type
from browserbase.types.emails import (
    Inbox,
    InboxListResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestInboxes:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Browserbase) -> None:
        inbox = client.emails.inboxes.create(
            address="dev@stainless.com",
        )
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Browserbase) -> None:
        inbox = client.emails.inboxes.create(
            address="dev@stainless.com",
            name="x",
        )
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Browserbase) -> None:
        response = client.emails.inboxes.with_raw_response.create(
            address="dev@stainless.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = response.parse()
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Browserbase) -> None:
        with client.emails.inboxes.with_streaming_response.create(
            address="dev@stainless.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = response.parse()
            assert_matches_type(Inbox, inbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Browserbase) -> None:
        inbox = client.emails.inboxes.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Browserbase) -> None:
        response = client.emails.inboxes.with_raw_response.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = response.parse()
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Browserbase) -> None:
        with client.emails.inboxes.with_streaming_response.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = response.parse()
            assert_matches_type(Inbox, inbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.emails.inboxes.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Browserbase) -> None:
        inbox = client.emails.inboxes.update(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
            name="x",
        )
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Browserbase) -> None:
        response = client.emails.inboxes.with_raw_response.update(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
            name="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = response.parse()
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Browserbase) -> None:
        with client.emails.inboxes.with_streaming_response.update(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
            name="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = response.parse()
            assert_matches_type(Inbox, inbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.emails.inboxes.with_raw_response.update(
                id="",
                name="x",
            )

    @parametrize
    def test_method_list(self, client: Browserbase) -> None:
        inbox = client.emails.inboxes.list()
        assert_matches_type(InboxListResponse, inbox, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Browserbase) -> None:
        inbox = client.emails.inboxes.list(
            cursor="x",
            limit=1,
        )
        assert_matches_type(InboxListResponse, inbox, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Browserbase) -> None:
        response = client.emails.inboxes.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = response.parse()
        assert_matches_type(InboxListResponse, inbox, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Browserbase) -> None:
        with client.emails.inboxes.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = response.parse()
            assert_matches_type(InboxListResponse, inbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Browserbase) -> None:
        inbox = client.emails.inboxes.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert inbox is None

    @parametrize
    def test_raw_response_delete(self, client: Browserbase) -> None:
        response = client.emails.inboxes.with_raw_response.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = response.parse()
        assert inbox is None

    @parametrize
    def test_streaming_response_delete(self, client: Browserbase) -> None:
        with client.emails.inboxes.with_streaming_response.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = response.parse()
            assert inbox is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.emails.inboxes.with_raw_response.delete(
                "",
            )


class TestAsyncInboxes:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncBrowserbase) -> None:
        inbox = await async_client.emails.inboxes.create(
            address="dev@stainless.com",
        )
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        inbox = await async_client.emails.inboxes.create(
            address="dev@stainless.com",
            name="x",
        )
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.inboxes.with_raw_response.create(
            address="dev@stainless.com",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = await response.parse()
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.inboxes.with_streaming_response.create(
            address="dev@stainless.com",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = await response.parse()
            assert_matches_type(Inbox, inbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncBrowserbase) -> None:
        inbox = await async_client.emails.inboxes.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.inboxes.with_raw_response.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = await response.parse()
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.inboxes.with_streaming_response.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = await response.parse()
            assert_matches_type(Inbox, inbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.emails.inboxes.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncBrowserbase) -> None:
        inbox = await async_client.emails.inboxes.update(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
            name="x",
        )
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.inboxes.with_raw_response.update(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
            name="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = await response.parse()
        assert_matches_type(Inbox, inbox, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.inboxes.with_streaming_response.update(
            id="E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
            name="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = await response.parse()
            assert_matches_type(Inbox, inbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.emails.inboxes.with_raw_response.update(
                id="",
                name="x",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncBrowserbase) -> None:
        inbox = await async_client.emails.inboxes.list()
        assert_matches_type(InboxListResponse, inbox, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        inbox = await async_client.emails.inboxes.list(
            cursor="x",
            limit=1,
        )
        assert_matches_type(InboxListResponse, inbox, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.inboxes.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = await response.parse()
        assert_matches_type(InboxListResponse, inbox, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.inboxes.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = await response.parse()
            assert_matches_type(InboxListResponse, inbox, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncBrowserbase) -> None:
        inbox = await async_client.emails.inboxes.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert inbox is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.inboxes.with_raw_response.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        inbox = await response.parse()
        assert inbox is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.inboxes.with_streaming_response.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            inbox = await response.parse()
            assert inbox is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.emails.inboxes.with_raw_response.delete(
                "",
            )
