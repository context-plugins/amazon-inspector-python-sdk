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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.batch_get_finding_details_error import (
    BatchGetFindingDetailsErrorBody,
    batch_get_finding_details_error_mapper,
)
from ..errors.describe_findings_error import DescribeFindingsErrorBody, describe_findings_error_mapper
from ..errors.get_findings_report_status_error import (
    GetFindingsReportStatusErrorBody,
    get_findings_report_status_error_mapper,
)
from ..errors.list_finding_aggregations_error import (
    ListFindingAggregationsErrorBody,
    list_finding_aggregations_error_mapper,
)
from ..errors.list_findings_error import ListFindingsErrorBody, list_findings_error_mapper
from ..errors.list_findings_inspector2_findings_api_error import (
    ListFindingsInspector2FindingsApiErrorBody,
    list_findings_inspector2_findings_api_error_mapper,
)
from ..models.batch_get_finding_details_response import BatchGetFindingDetailsResponse
from ..models.enums.x_amz_target_inspector2_findings_api import XAmzTargetInspector2FindingsApiOrStr
from ..models.enums.x_amz_target_list_findings import XAmzTargetListFindingsOrStr
from ..models.findings_aggregation_list_request import (
    FindingsAggregationListRequest,
    FindingsAggregationListRequestDict,
)
from ..models.findings_details_batch_get_request import (
    FindingsDetailsBatchGetRequest,
    FindingsDetailsBatchGetRequestDict,
)
from ..models.findings_list_request import FindingsListRequest, FindingsListRequestDict
from ..models.get_findings_report_status_response import GetFindingsReportStatusResponse
from ..models.list_finding_aggregations_response import ListFindingAggregationsResponse
from ..models.list_findings_response import ListFindingsResponse
from ..models.reporting_status_get_request import ReportingStatusGetRequest, ReportingStatusGetRequestDict
from ..server.server import Server


class Findings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FindingsWithRawResponse(client, server, auth)

    def batch_get_finding_details(
        self,
        *,
        body: FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetFindingDetailsResponse:
        """Gets vulnerability details for findings.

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
        return unwrap(self._with_raw_response.batch_get_finding_details(body=body, request_options=request_options))

    def describe_findings(
        self, x_amz_target: XAmzTargetInspector2FindingsApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the findings that are specified by the ARNs of the findings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_findings(x_amz_target, request_options=request_options))

    def get_findings_report_status(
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
        return unwrap(self._with_raw_response.get_findings_report_status(body=body, request_options=request_options))

    def list_finding_aggregations(
        self,
        *,
        body: FindingsAggregationListRequest | FindingsAggregationListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFindingAggregationsResponse:
        """Lists aggregated finding data for your environment based on specific criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_finding_aggregations(body=body, request_options=request_options))

    def list_findings(
        self,
        *,
        body: FindingsListRequest | FindingsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFindingsResponse:
        """Lists findings for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_findings(body=body, request_options=request_options))

    def list_findings_inspector2_findings_api(
        self, x_amz_target: XAmzTargetListFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists findings that are generated by the assessment runs that are specified by the ARNs of the assessment
        runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_findings_inspector2_findings_api(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FindingsWithRawResponse:
        return self._with_raw_response


class AsyncFindings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFindingsWithRawResponse(client, server, auth)

    async def batch_get_finding_details(
        self,
        *,
        body: FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetFindingDetailsResponse:
        """Gets vulnerability details for findings.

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
            await self._with_raw_response.batch_get_finding_details(body=body, request_options=request_options)
        )

    async def describe_findings(
        self,
        x_amz_target: XAmzTargetInspector2FindingsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the findings that are specified by the ARNs of the findings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidInputException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_findings(x_amz_target, request_options=request_options))

    async def get_findings_report_status(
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
            await self._with_raw_response.get_findings_report_status(body=body, request_options=request_options)
        )

    async def list_finding_aggregations(
        self,
        *,
        body: FindingsAggregationListRequest | FindingsAggregationListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFindingAggregationsResponse:
        """Lists aggregated finding data for your environment based on specific criteria.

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
            await self._with_raw_response.list_finding_aggregations(body=body, request_options=request_options)
        )

    async def list_findings(
        self,
        *,
        body: FindingsListRequest | FindingsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFindingsResponse:
        """Lists findings for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_findings(body=body, request_options=request_options))

    async def list_findings_inspector2_findings_api(
        self, x_amz_target: XAmzTargetListFindingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists findings that are generated by the assessment runs that are specified by the ARNs of the assessment
        runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException InvalidInputException; NoSuchEntityException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_findings_inspector2_findings_api(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFindingsWithRawResponse:
        return self._with_raw_response


class FindingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_finding_details(
        self,
        *,
        body: FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetFindingDetailsResponse, BatchGetFindingDetailsErrorBody]:
        """Gets vulnerability details for findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/details/batch/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetFindingDetailsResponse],
            error_mapper=batch_get_finding_details_error_mapper,
            request_options=request_options,
        )

    def describe_findings(
        self, x_amz_target: XAmzTargetInspector2FindingsApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeFindingsErrorBody]:
        """Describes the findings that are specified by the ARNs of the findings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeFindings"),
            headers=[
                param[XAmzTargetInspector2FindingsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_findings_error_mapper,
            request_options=request_options,
        )

    def get_findings_report_status(
        self,
        *,
        body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsReportStatusResponse, GetFindingsReportStatusErrorBody]:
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
            error_mapper=get_findings_report_status_error_mapper,
            request_options=request_options,
        )

    def list_finding_aggregations(
        self,
        *,
        body: FindingsAggregationListRequest | FindingsAggregationListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingAggregationsResponse, ListFindingAggregationsErrorBody]:
        """Lists aggregated finding data for your environment based on specific criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/aggregation/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsAggregationListRequest | FindingsAggregationListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFindingAggregationsResponse],
            error_mapper=list_finding_aggregations_error_mapper,
            request_options=request_options,
        )

    def list_findings(
        self,
        *,
        body: FindingsListRequest | FindingsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]:
        """Lists findings for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsListRequest | FindingsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFindingsResponse],
            error_mapper=list_findings_error_mapper,
            request_options=request_options,
        )

    def list_findings_inspector2_findings_api(
        self, x_amz_target: XAmzTargetListFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFindingsInspector2FindingsApiErrorBody]:
        """Lists findings that are generated by the assessment runs that are specified by the ARNs of the assessment
        runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListFindings"),
            headers=[
                param[XAmzTargetListFindingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_findings_inspector2_findings_api_error_mapper,
            request_options=request_options,
        )


class AsyncFindingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_finding_details(
        self,
        *,
        body: FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetFindingDetailsResponse, BatchGetFindingDetailsErrorBody]:
        """Gets vulnerability details for findings.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/details/batch/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsDetailsBatchGetRequest | FindingsDetailsBatchGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetFindingDetailsResponse],
            error_mapper=batch_get_finding_details_error_mapper,
            request_options=request_options,
        )

    async def describe_findings(
        self,
        x_amz_target: XAmzTargetInspector2FindingsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeFindingsErrorBody]:
        """Describes the findings that are specified by the ARNs of the findings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#DescribeFindings"),
            headers=[
                param[XAmzTargetInspector2FindingsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_findings_error_mapper,
            request_options=request_options,
        )

    async def get_findings_report_status(
        self,
        *,
        body: ReportingStatusGetRequest | ReportingStatusGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFindingsReportStatusResponse, GetFindingsReportStatusErrorBody]:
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
            error_mapper=get_findings_report_status_error_mapper,
            request_options=request_options,
        )

    async def list_finding_aggregations(
        self,
        *,
        body: FindingsAggregationListRequest | FindingsAggregationListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingAggregationsResponse, ListFindingAggregationsErrorBody]:
        """Lists aggregated finding data for your environment based on specific criteria.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/aggregation/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsAggregationListRequest | FindingsAggregationListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFindingAggregationsResponse],
            error_mapper=list_finding_aggregations_error_mapper,
            request_options=request_options,
        )

    async def list_findings(
        self,
        *,
        body: FindingsListRequest | FindingsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFindingsResponse, ListFindingsErrorBody]:
        """Lists findings for your environment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/findings/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FindingsListRequest | FindingsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFindingsResponse],
            error_mapper=list_findings_error_mapper,
            request_options=request_options,
        )

    async def list_findings_inspector2_findings_api(
        self, x_amz_target: XAmzTargetListFindingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFindingsInspector2FindingsApiErrorBody]:
        """Lists findings that are generated by the assessment runs that are specified by the ARNs of the assessment
        runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_inspector2_assessment_run_api("/#ListFindings"),
            headers=[
                param[XAmzTargetListFindingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_findings_inspector2_findings_api_error_mapper,
            request_options=request_options,
        )
