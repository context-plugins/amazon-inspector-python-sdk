from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.search_vulnerabilities_error import SearchVulnerabilitiesErrorBody, search_vulnerabilities_error_mapper
from ..models.search_vulnerabilities_response import SearchVulnerabilitiesResponse
from ..models.vulnerabilities_search_request import VulnerabilitiesSearchRequest, VulnerabilitiesSearchRequestDict
from ..server.server import Server


class Vulnerabilities:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VulnerabilitiesWithRawResponse(client, server, auth)

    def search_vulnerabilities(
        self,
        *,
        body: VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchVulnerabilitiesResponse:
        """Lists Amazon Inspector coverage details for a specific vulnerability.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.search_vulnerabilities(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> VulnerabilitiesWithRawResponse:
        return self._with_raw_response


class AsyncVulnerabilities:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVulnerabilitiesWithRawResponse(client, server, auth)

    async def search_vulnerabilities(
        self,
        *,
        body: VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchVulnerabilitiesResponse:
        """Lists Amazon Inspector coverage details for a specific vulnerability.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.search_vulnerabilities(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVulnerabilitiesWithRawResponse:
        return self._with_raw_response


class VulnerabilitiesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def search_vulnerabilities(
        self,
        *,
        body: VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchVulnerabilitiesResponse, SearchVulnerabilitiesErrorBody]:
        """Lists Amazon Inspector coverage details for a specific vulnerability.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/vulnerabilities/search"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchVulnerabilitiesResponse],
            error_mapper=search_vulnerabilities_error_mapper,
            request_options=request_options,
        )


class AsyncVulnerabilitiesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def search_vulnerabilities(
        self,
        *,
        body: VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchVulnerabilitiesResponse, SearchVulnerabilitiesErrorBody]:
        """Lists Amazon Inspector coverage details for a specific vulnerability.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/vulnerabilities/search"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[VulnerabilitiesSearchRequest | VulnerabilitiesSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchVulnerabilitiesResponse],
            error_mapper=search_vulnerabilities_error_mapper,
            request_options=request_options,
        )
