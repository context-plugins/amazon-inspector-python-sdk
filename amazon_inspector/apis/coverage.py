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
from ..errors.list_coverage_error import ListCoverageErrorBody, list_coverage_error_mapper
from ..errors.list_coverage_statistics_error import (
    ListCoverageStatisticsErrorBody,
    list_coverage_statistics_error_mapper,
)
from ..models.coverage_list_request import CoverageListRequest, CoverageListRequestDict
from ..models.coverage_statistics_list_request import CoverageStatisticsListRequest, CoverageStatisticsListRequestDict
from ..models.list_coverage_response import ListCoverageResponse
from ..models.list_coverage_statistics_response import ListCoverageStatisticsResponse
from ..server.server import Server


class Coverage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CoverageWithRawResponse(client, server, auth)

    def list_coverage(
        self,
        *,
        body: CoverageListRequest | CoverageListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoverageResponse:
        """Lists coverage details for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_coverage(body=body, request_options=request_options))

    def list_coverage_statistics(
        self,
        *,
        body: CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoverageStatisticsResponse:
        """Lists Amazon Inspector coverage statistics for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_coverage_statistics(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CoverageWithRawResponse:
        return self._with_raw_response


class AsyncCoverage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCoverageWithRawResponse(client, server, auth)

    async def list_coverage(
        self,
        *,
        body: CoverageListRequest | CoverageListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoverageResponse:
        """Lists coverage details for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_coverage(body=body, request_options=request_options))

    async def list_coverage_statistics(
        self,
        *,
        body: CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoverageStatisticsResponse:
        """Lists Amazon Inspector coverage statistics for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_coverage_statistics(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCoverageWithRawResponse:
        return self._with_raw_response


class CoverageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_coverage(
        self,
        *,
        body: CoverageListRequest | CoverageListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoverageResponse, ListCoverageErrorBody]:
        """Lists coverage details for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/coverage/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoverageListRequest | CoverageListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoverageResponse],
            error_mapper=list_coverage_error_mapper,
            request_options=request_options,
        )

    def list_coverage_statistics(
        self,
        *,
        body: CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoverageStatisticsResponse, ListCoverageStatisticsErrorBody]:
        """Lists Amazon Inspector coverage statistics for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/coverage/statistics/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoverageStatisticsResponse],
            error_mapper=list_coverage_statistics_error_mapper,
            request_options=request_options,
        )


class AsyncCoverageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_coverage(
        self,
        *,
        body: CoverageListRequest | CoverageListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoverageResponse, ListCoverageErrorBody]:
        """Lists coverage details for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/coverage/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoverageListRequest | CoverageListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoverageResponse],
            error_mapper=list_coverage_error_mapper,
            request_options=request_options,
        )

    async def list_coverage_statistics(
        self,
        *,
        body: CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoverageStatisticsResponse, ListCoverageStatisticsErrorBody]:
        """Lists Amazon Inspector coverage statistics for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/coverage/statistics/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CoverageStatisticsListRequest | CoverageStatisticsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoverageStatisticsResponse],
            error_mapper=list_coverage_statistics_error_mapper,
            request_options=request_options,
        )
