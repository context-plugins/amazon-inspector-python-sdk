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
from ..errors.cancel_findings_report_error import CancelFindingsReportErrorBody, cancel_findings_report_error_mapper
from ..errors.create_findings_report_error import CreateFindingsReportErrorBody, create_findings_report_error_mapper
from ..errors.get_findings_report_status2_error import (
    GetFindingsReportStatus2ErrorBody,
    get_findings_report_status2_error_mapper,
)
from ..models.cancel_findings_report_response import CancelFindingsReportResponse
from ..models.create_findings_report_response import CreateFindingsReportResponse
from ..models.get_findings_report_status_response import GetFindingsReportStatusResponse
from ..models.reporting_cancel_request import ReportingCancelRequest, ReportingCancelRequestDict
from ..models.reporting_create_request import ReportingCreateRequest, ReportingCreateRequestDict
from ..models.reporting_status_get_request import ReportingStatusGetRequest, ReportingStatusGetRequestDict
from ..server.server import Server


class Reporting:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReportingWithRawResponse(client, server, auth)

    def cancel_findings_report(
        self,
        *,
        body: ReportingCancelRequest | ReportingCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelFindingsReportResponse:
        """Cancels the given findings report.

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
        return unwrap(self._with_raw_response.cancel_findings_report(body=body, request_options=request_options))

    def create_findings_report(
        self,
        *,
        body: ReportingCreateRequest | ReportingCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFindingsReportResponse:
        """Creates a finding report. By default only ACTIVE findings are returned in the report. To see SUPRESSED or
        CLOSED findings you must specify a value for the findingStatus filter criteria.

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
        return unwrap(self._with_raw_response.create_findings_report(body=body, request_options=request_options))

    def get_findings_report_status2(
        self,
        *,
        body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFindingsReportStatusResponse:
        """Gets the status of a findings report.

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
        return unwrap(self._with_raw_response.get_findings_report_status2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ReportingWithRawResponse:
        return self._with_raw_response


class AsyncReporting:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReportingWithRawResponse(client, server, auth)

    async def cancel_findings_report(
        self,
        *,
        body: ReportingCancelRequest | ReportingCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelFindingsReportResponse:
        """Cancels the given findings report.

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
        return unwrap(await self._with_raw_response.cancel_findings_report(body=body, request_options=request_options))

    async def create_findings_report(
        self,
        *,
        body: ReportingCreateRequest | ReportingCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFindingsReportResponse:
        """Creates a finding report. By default only ACTIVE findings are returned in the report. To see SUPRESSED or
        CLOSED findings you must specify a value for the findingStatus filter criteria.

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
        return unwrap(await self._with_raw_response.create_findings_report(body=body, request_options=request_options))

    async def get_findings_report_status2(
        self,
        *,
        body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFindingsReportStatusResponse:
        """Gets the status of a findings report.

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
            await self._with_raw_response.get_findings_report_status2(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncReportingWithRawResponse:
        return self._with_raw_response


class ReportingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_findings_report(
        self,
        *,
        body: ReportingCancelRequest | ReportingCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelFindingsReportResponse, CancelFindingsReportErrorBody]:
        """Cancels the given findings report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reporting/cancel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReportingCancelRequest | ReportingCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelFindingsReportResponse],
            error_mapper=cancel_findings_report_error_mapper,
            request_options=request_options,
        )

    def create_findings_report(
        self,
        *,
        body: ReportingCreateRequest | ReportingCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFindingsReportResponse, CreateFindingsReportErrorBody]:
        """Creates a finding report. By default only ACTIVE findings are returned in the report. To see SUPRESSED or
        CLOSED findings you must specify a value for the findingStatus filter criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reporting/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReportingCreateRequest | ReportingCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFindingsReportResponse],
            error_mapper=create_findings_report_error_mapper,
            request_options=request_options,
        )

    def get_findings_report_status2(
        self,
        *,
        body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsReportStatusResponse, GetFindingsReportStatus2ErrorBody]:
        """Gets the status of a findings report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reporting/status/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReportingStatusGetRequest | ReportingStatusGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFindingsReportStatusResponse],
            error_mapper=get_findings_report_status2_error_mapper,
            request_options=request_options,
        )


class AsyncReportingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_findings_report(
        self,
        *,
        body: ReportingCancelRequest | ReportingCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelFindingsReportResponse, CancelFindingsReportErrorBody]:
        """Cancels the given findings report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reporting/cancel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReportingCancelRequest | ReportingCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelFindingsReportResponse],
            error_mapper=cancel_findings_report_error_mapper,
            request_options=request_options,
        )

    async def create_findings_report(
        self,
        *,
        body: ReportingCreateRequest | ReportingCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFindingsReportResponse, CreateFindingsReportErrorBody]:
        """Creates a finding report. By default only ACTIVE findings are returned in the report. To see SUPRESSED or
        CLOSED findings you must specify a value for the findingStatus filter criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reporting/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReportingCreateRequest | ReportingCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFindingsReportResponse],
            error_mapper=create_findings_report_error_mapper,
            request_options=request_options,
        )

    async def get_findings_report_status2(
        self,
        *,
        body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsReportStatusResponse, GetFindingsReportStatus2ErrorBody]:
        """Gets the status of a findings report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/reporting/status/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ReportingStatusGetRequest | ReportingStatusGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFindingsReportStatusResponse],
            error_mapper=get_findings_report_status2_error_mapper,
            request_options=request_options,
        )
