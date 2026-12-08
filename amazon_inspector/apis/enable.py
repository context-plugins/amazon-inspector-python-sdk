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
from ..errors.enable_error import EnableErrorBody, enable_error_mapper
from ..models.enable_request import EnableRequest, EnableRequestDict
from ..models.enable_response import EnableResponse
from ..server.server import Server


class Enable:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnableWithRawResponse(client, server, auth)

    def enable(
        self,
        *,
        body: EnableRequest | EnableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EnableResponse:
        """Enables Amazon Inspector scans for one or more Amazon Web Services accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.enable(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> EnableWithRawResponse:
        return self._with_raw_response


class AsyncEnable:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnableWithRawResponse(client, server, auth)

    async def enable(
        self,
        *,
        body: EnableRequest | EnableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EnableResponse:
        """Enables Amazon Inspector scans for one or more Amazon Web Services accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.enable(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEnableWithRawResponse:
        return self._with_raw_response


class EnableWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def enable(
        self,
        *,
        body: EnableRequest | EnableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EnableResponse, EnableErrorBody]:
        """Enables Amazon Inspector scans for one or more Amazon Web Services accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/enable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnableRequest | EnableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EnableResponse],
            error_mapper=enable_error_mapper,
            request_options=request_options,
        )


class AsyncEnableWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def enable(
        self,
        *,
        body: EnableRequest | EnableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EnableResponse, EnableErrorBody]:
        """Enables Amazon Inspector scans for one or more Amazon Web Services accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/enable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EnableRequest | EnableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EnableResponse],
            error_mapper=enable_error_mapper,
            request_options=request_options,
        )
