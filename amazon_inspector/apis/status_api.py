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
from ..errors.batch_get_account_status_error import (
    BatchGetAccountStatusErrorBody,
    batch_get_account_status_error_mapper,
)
from ..models.batch_get_account_status_response import BatchGetAccountStatusResponse
from ..models.status_batch_get_request import StatusBatchGetRequest, StatusBatchGetRequestDict
from ..server.server import Server


class StatusApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StatusApiWithRawResponse(client, server, auth)

    def batch_get_account_status(
        self,
        *,
        body: StatusBatchGetRequest | StatusBatchGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetAccountStatusResponse:
        """Retrieves the Amazon Inspector status of multiple Amazon Web Services accounts within your environment.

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
        return unwrap(self._with_raw_response.batch_get_account_status(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> StatusApiWithRawResponse:
        return self._with_raw_response


class AsyncStatusApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStatusApiWithRawResponse(client, server, auth)

    async def batch_get_account_status(
        self,
        *,
        body: StatusBatchGetRequest | StatusBatchGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetAccountStatusResponse:
        """Retrieves the Amazon Inspector status of multiple Amazon Web Services accounts within your environment.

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
        return unwrap(
            await self._with_raw_response.batch_get_account_status(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStatusApiWithRawResponse:
        return self._with_raw_response


class StatusApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_account_status(
        self,
        *,
        body: StatusBatchGetRequest | StatusBatchGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetAccountStatusResponse, BatchGetAccountStatusErrorBody]:
        """Retrieves the Amazon Inspector status of multiple Amazon Web Services accounts within your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/status/batch/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StatusBatchGetRequest | StatusBatchGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetAccountStatusResponse],
            error_mapper=batch_get_account_status_error_mapper,
            request_options=request_options,
        )


class AsyncStatusApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_account_status(
        self,
        *,
        body: StatusBatchGetRequest | StatusBatchGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetAccountStatusResponse, BatchGetAccountStatusErrorBody]:
        """Retrieves the Amazon Inspector status of multiple Amazon Web Services accounts within your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/status/batch/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StatusBatchGetRequest | StatusBatchGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetAccountStatusResponse],
            error_mapper=batch_get_account_status_error_mapper,
            request_options=request_options,
        )
