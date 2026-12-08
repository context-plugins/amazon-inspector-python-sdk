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
from ..errors.batch_get_member_ec2_deep_inspection_status_error import (
    BatchGetMemberEc2DeepInspectionStatusErrorBody,
    batch_get_member_ec2_deep_inspection_status_error_mapper,
)
from ..errors.batch_update_member_ec2_deep_inspection_status_error import (
    BatchUpdateMemberEc2DeepInspectionStatusErrorBody,
    batch_update_member_ec2_deep_inspection_status_error_mapper,
)
from ..models.batch_get_member_ec2_deep_inspection_status_response import BatchGetMemberEc2DeepInspectionStatusResponse
from ..models.batch_update_member_ec2_deep_inspection_status_response import (
    BatchUpdateMemberEc2DeepInspectionStatusResponse,
)
from ..models.ec2_deepinspectionstatus_member_batch_get_request import (
    Ec2DeepinspectionstatusMemberBatchGetRequest,
    Ec2DeepinspectionstatusMemberBatchGetRequestDict,
)
from ..models.ec2_deepinspectionstatus_member_batch_update_request import (
    Ec2DeepinspectionstatusMemberBatchUpdateRequest,
    Ec2DeepinspectionstatusMemberBatchUpdateRequestDict,
)
from ..server.server import Server


class Ec2Deepinspectionstatus:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Ec2DeepinspectionstatusWithRawResponse(client, server, auth)

    def batch_get_member_ec2_deep_inspection_status(
        self,
        *,
        body: (
            Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetMemberEc2DeepInspectionStatusResponse:
        """Retrieves Amazon Inspector deep inspection activation status of multiple member accounts within your
        organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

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
            self._with_raw_response.batch_get_member_ec2_deep_inspection_status(
                body=body, request_options=request_options
            ),
        )

    def batch_update_member_ec2_deep_inspection_status(
        self,
        *,
        body: (
            Ec2DeepinspectionstatusMemberBatchUpdateRequest | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpdateMemberEc2DeepInspectionStatusResponse:
        """Activates or deactivates Amazon Inspector deep inspection for the provided member accounts in your
        organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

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
            self._with_raw_response.batch_update_member_ec2_deep_inspection_status(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Ec2DeepinspectionstatusWithRawResponse:
        return self._with_raw_response


class AsyncEc2Deepinspectionstatus:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEc2DeepinspectionstatusWithRawResponse(client, server, auth)

    async def batch_get_member_ec2_deep_inspection_status(
        self,
        *,
        body: (
            Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetMemberEc2DeepInspectionStatusResponse:
        """Retrieves Amazon Inspector deep inspection activation status of multiple member accounts within your
        organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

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
            await self._with_raw_response.batch_get_member_ec2_deep_inspection_status(
                body=body, request_options=request_options
            ),
        )

    async def batch_update_member_ec2_deep_inspection_status(
        self,
        *,
        body: (
            Ec2DeepinspectionstatusMemberBatchUpdateRequest | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpdateMemberEc2DeepInspectionStatusResponse:
        """Activates or deactivates Amazon Inspector deep inspection for the provided member accounts in your
        organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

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
            await self._with_raw_response.batch_update_member_ec2_deep_inspection_status(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEc2DeepinspectionstatusWithRawResponse:
        return self._with_raw_response


class Ec2DeepinspectionstatusWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_member_ec2_deep_inspection_status(
        self,
        *,
        body: (
            Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetMemberEc2DeepInspectionStatusResponse, BatchGetMemberEc2DeepInspectionStatusErrorBody]:
        """Retrieves Amazon Inspector deep inspection activation status of multiple member accounts within your
        organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionstatus/member/batch/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetMemberEc2DeepInspectionStatusResponse],
            error_mapper=batch_get_member_ec2_deep_inspection_status_error_mapper,
            request_options=request_options,
        )

    def batch_update_member_ec2_deep_inspection_status(
        self,
        *,
        body: (
            Ec2DeepinspectionstatusMemberBatchUpdateRequest | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateMemberEc2DeepInspectionStatusResponse, BatchUpdateMemberEc2DeepInspectionStatusErrorBody]:
        """Activates or deactivates Amazon Inspector deep inspection for the provided member accounts in your
        organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionstatus/member/batch/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    Ec2DeepinspectionstatusMemberBatchUpdateRequest
                    | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchUpdateMemberEc2DeepInspectionStatusResponse],
            error_mapper=batch_update_member_ec2_deep_inspection_status_error_mapper,
            request_options=request_options,
        )


class AsyncEc2DeepinspectionstatusWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_member_ec2_deep_inspection_status(
        self,
        *,
        body: (
            Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetMemberEc2DeepInspectionStatusResponse, BatchGetMemberEc2DeepInspectionStatusErrorBody]:
        """Retrieves Amazon Inspector deep inspection activation status of multiple member accounts within your
        organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionstatus/member/batch/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                Ec2DeepinspectionstatusMemberBatchGetRequest | Ec2DeepinspectionstatusMemberBatchGetRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetMemberEc2DeepInspectionStatusResponse],
            error_mapper=batch_get_member_ec2_deep_inspection_status_error_mapper,
            request_options=request_options,
        )

    async def batch_update_member_ec2_deep_inspection_status(
        self,
        *,
        body: (
            Ec2DeepinspectionstatusMemberBatchUpdateRequest | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateMemberEc2DeepInspectionStatusResponse, BatchUpdateMemberEc2DeepInspectionStatusErrorBody]:
        """Activates or deactivates Amazon Inspector deep inspection for the provided member accounts in your
        organization. You must be the delegated administrator of an organization in Amazon Inspector to use this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionstatus/member/batch/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    Ec2DeepinspectionstatusMemberBatchUpdateRequest
                    | Ec2DeepinspectionstatusMemberBatchUpdateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchUpdateMemberEc2DeepInspectionStatusResponse],
            error_mapper=batch_update_member_ec2_deep_inspection_status_error_mapper,
            request_options=request_options,
        )
