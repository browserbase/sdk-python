# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from browserbase import Browserbase, AsyncBrowserbase
from tests.utils import assert_matches_type
from browserbase.types.emails import EmailDomain, DomainListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDomains:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Browserbase) -> None:
        domain = client.emails.domains.create(
            domain="x",
        )
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Browserbase) -> None:
        response = client.emails.domains.with_raw_response.create(
            domain="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = response.parse()
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Browserbase) -> None:
        with client.emails.domains.with_streaming_response.create(
            domain="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = response.parse()
            assert_matches_type(EmailDomain, domain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Browserbase) -> None:
        domain = client.emails.domains.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Browserbase) -> None:
        response = client.emails.domains.with_raw_response.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = response.parse()
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Browserbase) -> None:
        with client.emails.domains.with_streaming_response.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = response.parse()
            assert_matches_type(EmailDomain, domain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.emails.domains.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_list(self, client: Browserbase) -> None:
        domain = client.emails.domains.list()
        assert_matches_type(DomainListResponse, domain, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Browserbase) -> None:
        domain = client.emails.domains.list(
            cursor="x",
            limit=1,
        )
        assert_matches_type(DomainListResponse, domain, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Browserbase) -> None:
        response = client.emails.domains.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = response.parse()
        assert_matches_type(DomainListResponse, domain, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Browserbase) -> None:
        with client.emails.domains.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = response.parse()
            assert_matches_type(DomainListResponse, domain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Browserbase) -> None:
        domain = client.emails.domains.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert domain is None

    @parametrize
    def test_raw_response_delete(self, client: Browserbase) -> None:
        response = client.emails.domains.with_raw_response.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = response.parse()
        assert domain is None

    @parametrize
    def test_streaming_response_delete(self, client: Browserbase) -> None:
        with client.emails.domains.with_streaming_response.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = response.parse()
            assert domain is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.emails.domains.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_verify(self, client: Browserbase) -> None:
        domain = client.emails.domains.verify(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    def test_raw_response_verify(self, client: Browserbase) -> None:
        response = client.emails.domains.with_raw_response.verify(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = response.parse()
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    def test_streaming_response_verify(self, client: Browserbase) -> None:
        with client.emails.domains.with_streaming_response.verify(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = response.parse()
            assert_matches_type(EmailDomain, domain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_verify(self, client: Browserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            client.emails.domains.with_raw_response.verify(
                "",
            )


class TestAsyncDomains:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncBrowserbase) -> None:
        domain = await async_client.emails.domains.create(
            domain="x",
        )
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.domains.with_raw_response.create(
            domain="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = await response.parse()
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.domains.with_streaming_response.create(
            domain="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = await response.parse()
            assert_matches_type(EmailDomain, domain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncBrowserbase) -> None:
        domain = await async_client.emails.domains.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.domains.with_raw_response.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = await response.parse()
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.domains.with_streaming_response.retrieve(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = await response.parse()
            assert_matches_type(EmailDomain, domain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.emails.domains.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncBrowserbase) -> None:
        domain = await async_client.emails.domains.list()
        assert_matches_type(DomainListResponse, domain, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncBrowserbase) -> None:
        domain = await async_client.emails.domains.list(
            cursor="x",
            limit=1,
        )
        assert_matches_type(DomainListResponse, domain, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.domains.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = await response.parse()
        assert_matches_type(DomainListResponse, domain, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.domains.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = await response.parse()
            assert_matches_type(DomainListResponse, domain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncBrowserbase) -> None:
        domain = await async_client.emails.domains.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert domain is None

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.domains.with_raw_response.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = await response.parse()
        assert domain is None

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.domains.with_streaming_response.delete(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = await response.parse()
            assert domain is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.emails.domains.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_verify(self, async_client: AsyncBrowserbase) -> None:
        domain = await async_client.emails.domains.verify(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    async def test_raw_response_verify(self, async_client: AsyncBrowserbase) -> None:
        response = await async_client.emails.domains.with_raw_response.verify(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        domain = await response.parse()
        assert_matches_type(EmailDomain, domain, path=["response"])

    @parametrize
    async def test_streaming_response_verify(self, async_client: AsyncBrowserbase) -> None:
        async with async_client.emails.domains.with_streaming_response.verify(
            "E1CB97d8-Ddf3-aAae-0Afa-1A3C33cFaADc",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            domain = await response.parse()
            assert_matches_type(EmailDomain, domain, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_verify(self, async_client: AsyncBrowserbase) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `id` but received ''"):
            await async_client.emails.domains.with_raw_response.verify(
                "",
            )
