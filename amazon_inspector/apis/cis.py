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
from ..errors.create_cis_scan_configuration_error import (
    CreateCisScanConfigurationErrorBody,
    create_cis_scan_configuration_error_mapper,
)
from ..errors.delete_cis_scan_configuration_error import (
    DeleteCisScanConfigurationErrorBody,
    delete_cis_scan_configuration_error_mapper,
)
from ..errors.get_cis_scan_report_error import GetCisScanReportErrorBody, get_cis_scan_report_error_mapper
from ..errors.get_cis_scan_result_details_error import (
    GetCisScanResultDetailsErrorBody,
    get_cis_scan_result_details_error_mapper,
)
from ..errors.list_cis_scan_configurations_error import (
    ListCisScanConfigurationsErrorBody,
    list_cis_scan_configurations_error_mapper,
)
from ..errors.list_cis_scan_results_aggregated_by_checks_error import (
    ListCisScanResultsAggregatedByChecksErrorBody,
    list_cis_scan_results_aggregated_by_checks_error_mapper,
)
from ..errors.list_cis_scan_results_aggregated_by_target_resource_error import (
    ListCisScanResultsAggregatedByTargetResourceErrorBody,
    list_cis_scan_results_aggregated_by_target_resource_error_mapper,
)
from ..errors.list_cis_scans_error import ListCisScansErrorBody, list_cis_scans_error_mapper
from ..errors.update_cis_scan_configuration_error import (
    UpdateCisScanConfigurationErrorBody,
    update_cis_scan_configuration_error_mapper,
)
from ..models.cis_scan_configuration_create_request import (
    CisScanConfigurationCreateRequest,
    CisScanConfigurationCreateRequestDict,
)
from ..models.cis_scan_configuration_list_request import (
    CisScanConfigurationListRequest,
    CisScanConfigurationListRequestDict,
)
from ..models.cis_scan_configuration_update_request import (
    CisScanConfigurationUpdateRequest,
    CisScanConfigurationUpdateRequestDict,
)
from ..models.cis_scan_list_request import CisScanListRequest, CisScanListRequestDict
from ..models.cis_scan_report_get_request import CisScanReportGetRequest, CisScanReportGetRequestDict
from ..models.cis_scan_result_check_list_request import CisScanResultCheckListRequest, CisScanResultCheckListRequestDict
from ..models.cis_scan_result_details_get_request import (
    CisScanResultDetailsGetRequest,
    CisScanResultDetailsGetRequestDict,
)
from ..models.cis_scan_result_resource_list_request import (
    CisScanResultResourceListRequest,
    CisScanResultResourceListRequestDict,
)
from ..models.create_cis_scan_configuration_response import CreateCisScanConfigurationResponse
from ..models.delete_cis_scan_configuration_response import (
    DeleteCisScanConfigurationResponse,
    DeleteCisScanConfigurationResponseDict,
)
from ..models.get_cis_scan_report_response import GetCisScanReportResponse
from ..models.get_cis_scan_result_details_response import GetCisScanResultDetailsResponse
from ..models.list_cis_scan_configurations_response import ListCisScanConfigurationsResponse
from ..models.list_cis_scan_results_aggregated_by_checks_response import ListCisScanResultsAggregatedByChecksResponse
from ..models.list_cis_scan_results_aggregated_by_target_resource_response import (
    ListCisScanResultsAggregatedByTargetResourceResponse,
)
from ..models.list_cis_scans_response import ListCisScansResponse
from ..models.update_cis_scan_configuration_response import UpdateCisScanConfigurationResponse
from ..server.server import Server


class Cis:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CisWithRawResponse(client, server, auth)

    def create_cis_scan_configuration(
        self,
        *,
        body: CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCisScanConfigurationResponse:
        """Creates a CIS scan configuration.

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
        return unwrap(self._with_raw_response.create_cis_scan_configuration(body=body, request_options=request_options))

    def delete_cis_scan_configuration(
        self,
        *,
        body: DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteCisScanConfigurationResponse:
        """Deletes a CIS scan configuration.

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
        return unwrap(self._with_raw_response.delete_cis_scan_configuration(body=body, request_options=request_options))

    def get_cis_scan_report(
        self,
        *,
        body: CisScanReportGetRequest | CisScanReportGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCisScanReportResponse:
        """Retrieves a CIS scan report.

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
        return unwrap(self._with_raw_response.get_cis_scan_report(body=body, request_options=request_options))

    def get_cis_scan_result_details(
        self,
        *,
        body: CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCisScanResultDetailsResponse:
        """Retrieves CIS scan result details.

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
        return unwrap(self._with_raw_response.get_cis_scan_result_details(body=body, request_options=request_options))

    def list_cis_scan_configurations(
        self,
        *,
        body: CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCisScanConfigurationsResponse:
        """Lists CIS scan configurations.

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
        return unwrap(self._with_raw_response.list_cis_scan_configurations(body=body, request_options=request_options))

    def list_cis_scan_results_aggregated_by_checks(
        self,
        *,
        body: CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCisScanResultsAggregatedByChecksResponse:
        """Lists scan results aggregated by checks.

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
            self._with_raw_response.list_cis_scan_results_aggregated_by_checks(
                body=body, request_options=request_options
            ),
        )

    def list_cis_scan_results_aggregated_by_target_resource(
        self,
        *,
        body: CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCisScanResultsAggregatedByTargetResourceResponse:
        """Lists scan results aggregated by a target resource.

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
            self._with_raw_response.list_cis_scan_results_aggregated_by_target_resource(
                body=body, request_options=request_options
            ),
        )

    def list_cis_scans(
        self,
        *,
        body: CisScanListRequest | CisScanListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCisScansResponse:
        """Returns a CIS scan list.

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
        return unwrap(self._with_raw_response.list_cis_scans(body=body, request_options=request_options))

    def update_cis_scan_configuration(
        self,
        *,
        body: CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCisScanConfigurationResponse:
        """Updates a CIS scan configuration.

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
        return unwrap(self._with_raw_response.update_cis_scan_configuration(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CisWithRawResponse:
        return self._with_raw_response


class AsyncCis:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCisWithRawResponse(client, server, auth)

    async def create_cis_scan_configuration(
        self,
        *,
        body: CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCisScanConfigurationResponse:
        """Creates a CIS scan configuration.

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
            await self._with_raw_response.create_cis_scan_configuration(body=body, request_options=request_options)
        )

    async def delete_cis_scan_configuration(
        self,
        *,
        body: DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteCisScanConfigurationResponse:
        """Deletes a CIS scan configuration.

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
            await self._with_raw_response.delete_cis_scan_configuration(body=body, request_options=request_options)
        )

    async def get_cis_scan_report(
        self,
        *,
        body: CisScanReportGetRequest | CisScanReportGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCisScanReportResponse:
        """Retrieves a CIS scan report.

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
        return unwrap(await self._with_raw_response.get_cis_scan_report(body=body, request_options=request_options))

    async def get_cis_scan_result_details(
        self,
        *,
        body: CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCisScanResultDetailsResponse:
        """Retrieves CIS scan result details.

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
            await self._with_raw_response.get_cis_scan_result_details(body=body, request_options=request_options)
        )

    async def list_cis_scan_configurations(
        self,
        *,
        body: CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCisScanConfigurationsResponse:
        """Lists CIS scan configurations.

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
            await self._with_raw_response.list_cis_scan_configurations(body=body, request_options=request_options)
        )

    async def list_cis_scan_results_aggregated_by_checks(
        self,
        *,
        body: CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCisScanResultsAggregatedByChecksResponse:
        """Lists scan results aggregated by checks.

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
            await self._with_raw_response.list_cis_scan_results_aggregated_by_checks(
                body=body, request_options=request_options
            ),
        )

    async def list_cis_scan_results_aggregated_by_target_resource(
        self,
        *,
        body: CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCisScanResultsAggregatedByTargetResourceResponse:
        """Lists scan results aggregated by a target resource.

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
            await self._with_raw_response.list_cis_scan_results_aggregated_by_target_resource(
                body=body, request_options=request_options
            ),
        )

    async def list_cis_scans(
        self,
        *,
        body: CisScanListRequest | CisScanListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCisScansResponse:
        """Returns a CIS scan list.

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
        return unwrap(await self._with_raw_response.list_cis_scans(body=body, request_options=request_options))

    async def update_cis_scan_configuration(
        self,
        *,
        body: CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCisScanConfigurationResponse:
        """Updates a CIS scan configuration.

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
            await self._with_raw_response.update_cis_scan_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCisWithRawResponse:
        return self._with_raw_response


class CisWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cis_scan_configuration(
        self,
        *,
        body: CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCisScanConfigurationResponse, CreateCisScanConfigurationErrorBody]:
        """Creates a CIS scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-configuration/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCisScanConfigurationResponse],
            error_mapper=create_cis_scan_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_cis_scan_configuration(
        self,
        *,
        body: DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCisScanConfigurationResponse, DeleteCisScanConfigurationErrorBody]:
        """Deletes a CIS scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-configuration/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCisScanConfigurationResponse],
            error_mapper=delete_cis_scan_configuration_error_mapper,
            request_options=request_options,
        )

    def get_cis_scan_report(
        self,
        *,
        body: CisScanReportGetRequest | CisScanReportGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCisScanReportResponse, GetCisScanReportErrorBody]:
        """Retrieves a CIS scan report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan/report/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanReportGetRequest | CisScanReportGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCisScanReportResponse],
            error_mapper=get_cis_scan_report_error_mapper,
            request_options=request_options,
        )

    def get_cis_scan_result_details(
        self,
        *,
        body: CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCisScanResultDetailsResponse, GetCisScanResultDetailsErrorBody]:
        """Retrieves CIS scan result details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-result/details/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCisScanResultDetailsResponse],
            error_mapper=get_cis_scan_result_details_error_mapper,
            request_options=request_options,
        )

    def list_cis_scan_configurations(
        self,
        *,
        body: CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCisScanConfigurationsResponse, ListCisScanConfigurationsErrorBody]:
        """Lists CIS scan configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-configuration/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCisScanConfigurationsResponse],
            error_mapper=list_cis_scan_configurations_error_mapper,
            request_options=request_options,
        )

    def list_cis_scan_results_aggregated_by_checks(
        self,
        *,
        body: CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCisScanResultsAggregatedByChecksResponse, ListCisScanResultsAggregatedByChecksErrorBody]:
        """Lists scan results aggregated by checks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-result/check/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCisScanResultsAggregatedByChecksResponse],
            error_mapper=list_cis_scan_results_aggregated_by_checks_error_mapper,
            request_options=request_options,
        )

    def list_cis_scan_results_aggregated_by_target_resource(
        self,
        *,
        body: CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListCisScanResultsAggregatedByTargetResourceResponse, ListCisScanResultsAggregatedByTargetResourceErrorBody
    ]:
        """Lists scan results aggregated by a target resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-result/resource/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCisScanResultsAggregatedByTargetResourceResponse],
            error_mapper=list_cis_scan_results_aggregated_by_target_resource_error_mapper,
            request_options=request_options,
        )

    def list_cis_scans(
        self,
        *,
        body: CisScanListRequest | CisScanListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCisScansResponse, ListCisScansErrorBody]:
        """Returns a CIS scan list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanListRequest | CisScanListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCisScansResponse],
            error_mapper=list_cis_scans_error_mapper,
            request_options=request_options,
        )

    def update_cis_scan_configuration(
        self,
        *,
        body: CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCisScanConfigurationResponse, UpdateCisScanConfigurationErrorBody]:
        """Updates a CIS scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-configuration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCisScanConfigurationResponse],
            error_mapper=update_cis_scan_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncCisWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cis_scan_configuration(
        self,
        *,
        body: CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCisScanConfigurationResponse, CreateCisScanConfigurationErrorBody]:
        """Creates a CIS scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-configuration/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanConfigurationCreateRequest | CisScanConfigurationCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCisScanConfigurationResponse],
            error_mapper=create_cis_scan_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_cis_scan_configuration(
        self,
        *,
        body: DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCisScanConfigurationResponse, DeleteCisScanConfigurationErrorBody]:
        """Deletes a CIS scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-configuration/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteCisScanConfigurationResponse | DeleteCisScanConfigurationResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCisScanConfigurationResponse],
            error_mapper=delete_cis_scan_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_cis_scan_report(
        self,
        *,
        body: CisScanReportGetRequest | CisScanReportGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCisScanReportResponse, GetCisScanReportErrorBody]:
        """Retrieves a CIS scan report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan/report/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanReportGetRequest | CisScanReportGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCisScanReportResponse],
            error_mapper=get_cis_scan_report_error_mapper,
            request_options=request_options,
        )

    async def get_cis_scan_result_details(
        self,
        *,
        body: CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCisScanResultDetailsResponse, GetCisScanResultDetailsErrorBody]:
        """Retrieves CIS scan result details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-result/details/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanResultDetailsGetRequest | CisScanResultDetailsGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCisScanResultDetailsResponse],
            error_mapper=get_cis_scan_result_details_error_mapper,
            request_options=request_options,
        )

    async def list_cis_scan_configurations(
        self,
        *,
        body: CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCisScanConfigurationsResponse, ListCisScanConfigurationsErrorBody]:
        """Lists CIS scan configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-configuration/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanConfigurationListRequest | CisScanConfigurationListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCisScanConfigurationsResponse],
            error_mapper=list_cis_scan_configurations_error_mapper,
            request_options=request_options,
        )

    async def list_cis_scan_results_aggregated_by_checks(
        self,
        *,
        body: CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCisScanResultsAggregatedByChecksResponse, ListCisScanResultsAggregatedByChecksErrorBody]:
        """Lists scan results aggregated by checks.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-result/check/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanResultCheckListRequest | CisScanResultCheckListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCisScanResultsAggregatedByChecksResponse],
            error_mapper=list_cis_scan_results_aggregated_by_checks_error_mapper,
            request_options=request_options,
        )

    async def list_cis_scan_results_aggregated_by_target_resource(
        self,
        *,
        body: CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListCisScanResultsAggregatedByTargetResourceResponse, ListCisScanResultsAggregatedByTargetResourceErrorBody
    ]:
        """Lists scan results aggregated by a target resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-result/resource/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanResultResourceListRequest | CisScanResultResourceListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCisScanResultsAggregatedByTargetResourceResponse],
            error_mapper=list_cis_scan_results_aggregated_by_target_resource_error_mapper,
            request_options=request_options,
        )

    async def list_cis_scans(
        self,
        *,
        body: CisScanListRequest | CisScanListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCisScansResponse, ListCisScansErrorBody]:
        """Returns a CIS scan list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanListRequest | CisScanListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCisScansResponse],
            error_mapper=list_cis_scans_error_mapper,
            request_options=request_options,
        )

    async def update_cis_scan_configuration(
        self,
        *,
        body: CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCisScanConfigurationResponse, UpdateCisScanConfigurationErrorBody]:
        """Updates a CIS scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cis/scan-configuration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CisScanConfigurationUpdateRequest | CisScanConfigurationUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCisScanConfigurationResponse],
            error_mapper=update_cis_scan_configuration_error_mapper,
            request_options=request_options,
        )
