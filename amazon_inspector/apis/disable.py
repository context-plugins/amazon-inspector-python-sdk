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
from ..errors.disable_error import DisableErrorBody, disable_error_mapper
from ..models.disable_request import DisableRequest, DisableRequestDict
from ..models.disable_response import DisableResponse
from ..server.server import Server


class Disable:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DisableWithRawResponse(client, server, auth)

    def disable(
        self,
        *,
        body: DisableRequest | DisableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisableResponse:
        """Disables Amazon Inspector scans for one or more Amazon Web Services accounts. Disabling all scan types in an
        account disables the Amazon Inspector service.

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
        return unwrap(self._with_raw_response.disable(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DisableWithRawResponse:
        return self._with_raw_response


class AsyncDisable:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDisableWithRawResponse(client, server, auth)

    async def disable(
        self,
        *,
        body: DisableRequest | DisableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisableResponse:
        """Disables Amazon Inspector scans for one or more Amazon Web Services accounts. Disabling all scan types in an
        account disables the Amazon Inspector service.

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
        return unwrap(await self._with_raw_response.disable(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDisableWithRawResponse:
        return self._with_raw_response


class DisableWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable(
        self,
        *,
        body: DisableRequest | DisableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisableResponse, DisableErrorBody]:
        """Disables Amazon Inspector scans for one or more Amazon Web Services accounts. Disabling all scan types in an
        account disables the Amazon Inspector service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/disable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisableRequest | DisableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisableResponse],
            error_mapper=disable_error_mapper,
            request_options=request_options,
        )


class AsyncDisableWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable(
        self,
        *,
        body: DisableRequest | DisableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisableResponse, DisableErrorBody]:
        """Disables Amazon Inspector scans for one or more Amazon Web Services accounts. Disabling all scan types in an
        account disables the Amazon Inspector service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/disable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DisableRequest | DisableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisableResponse],
            error_mapper=disable_error_mapper,
            request_options=request_options,
        )
