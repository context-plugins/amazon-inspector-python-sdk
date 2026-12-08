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
from ..errors.list_usage_totals_error import ListUsageTotalsErrorBody, list_usage_totals_error_mapper
from ..models.list_usage_totals_response import ListUsageTotalsResponse
from ..models.usage_list_request import UsageListRequest, UsageListRequestDict
from ..server.server import Server


class UsageApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsageApiWithRawResponse(client, server, auth)

    def list_usage_totals(
        self,
        *,
        body: UsageListRequest | UsageListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListUsageTotalsResponse:
        """Lists the Amazon Inspector usage totals over the last 30 days.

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
        return unwrap(self._with_raw_response.list_usage_totals(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UsageApiWithRawResponse:
        return self._with_raw_response


class AsyncUsageApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsageApiWithRawResponse(client, server, auth)

    async def list_usage_totals(
        self,
        *,
        body: UsageListRequest | UsageListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListUsageTotalsResponse:
        """Lists the Amazon Inspector usage totals over the last 30 days.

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
        return unwrap(await self._with_raw_response.list_usage_totals(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUsageApiWithRawResponse:
        return self._with_raw_response


class UsageApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_usage_totals(
        self,
        *,
        body: UsageListRequest | UsageListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUsageTotalsResponse, ListUsageTotalsErrorBody]:
        """Lists the Amazon Inspector usage totals over the last 30 days.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/usage/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageListRequest | UsageListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListUsageTotalsResponse],
            error_mapper=list_usage_totals_error_mapper,
            request_options=request_options,
        )


class AsyncUsageApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_usage_totals(
        self,
        *,
        body: UsageListRequest | UsageListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUsageTotalsResponse, ListUsageTotalsErrorBody]:
        """Lists the Amazon Inspector usage totals over the last 30 days.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/usage/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsageListRequest | UsageListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListUsageTotalsResponse],
            error_mapper=list_usage_totals_error_mapper,
            request_options=request_options,
        )
