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
from ..errors.batch_get_free_trial_info_error import (
    BatchGetFreeTrialInfoErrorBody,
    batch_get_free_trial_info_error_mapper,
)
from ..models.batch_get_free_trial_info_response import BatchGetFreeTrialInfoResponse
from ..models.freetrialinfo_batchget_request import FreetrialinfoBatchgetRequest, FreetrialinfoBatchgetRequestDict
from ..server.server import Server


class FreetrialinfoApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FreetrialinfoApiWithRawResponse(client, server, auth)

    def batch_get_free_trial_info(
        self,
        *,
        body: FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetFreeTrialInfoResponse:
        """Gets free trial status for multiple Amazon Web Services accounts.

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
        return unwrap(self._with_raw_response.batch_get_free_trial_info(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FreetrialinfoApiWithRawResponse:
        return self._with_raw_response


class AsyncFreetrialinfoApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFreetrialinfoApiWithRawResponse(client, server, auth)

    async def batch_get_free_trial_info(
        self,
        *,
        body: FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetFreeTrialInfoResponse:
        """Gets free trial status for multiple Amazon Web Services accounts.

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
        return unwrap(
            await self._with_raw_response.batch_get_free_trial_info(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFreetrialinfoApiWithRawResponse:
        return self._with_raw_response


class FreetrialinfoApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_free_trial_info(
        self,
        *,
        body: FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetFreeTrialInfoResponse, BatchGetFreeTrialInfoErrorBody]:
        """Gets free trial status for multiple Amazon Web Services accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/freetrialinfo/batchget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetFreeTrialInfoResponse],
            error_mapper=batch_get_free_trial_info_error_mapper,
            request_options=request_options,
        )


class AsyncFreetrialinfoApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_free_trial_info(
        self,
        *,
        body: FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetFreeTrialInfoResponse, BatchGetFreeTrialInfoErrorBody]:
        """Gets free trial status for multiple Amazon Web Services accounts.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/freetrialinfo/batchget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetFreeTrialInfoResponse],
            error_mapper=batch_get_free_trial_info_error_mapper,
            request_options=request_options,
        )
