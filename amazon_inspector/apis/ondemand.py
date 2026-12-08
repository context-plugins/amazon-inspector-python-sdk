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
from ..errors.get_on_demand_scan_status_error import (
    GetOnDemandScanStatusErrorBody,
    get_on_demand_scan_status_error_mapper,
)
from ..errors.list_on_demand_scans_error import ListOnDemandScansErrorBody, list_on_demand_scans_error_mapper
from ..errors.start_on_demand_scan_error import StartOnDemandScanErrorBody, start_on_demand_scan_error_mapper
from ..models.get_on_demand_scan_status_response import GetOnDemandScanStatusResponse
from ..models.list_on_demand_scans_response import ListOnDemandScansResponse
from ..models.ondemand_scan_request import OndemandScanRequest, OndemandScanRequestDict
from ..models.ondemand_scan_status_request import OndemandScanStatusRequest, OndemandScanStatusRequestDict
from ..models.ondemand_scans_request import OndemandScansRequest, OndemandScansRequestDict
from ..models.start_on_demand_scan_response import StartOnDemandScanResponse
from ..server.server import Server


class Ondemand:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OndemandWithRawResponse(client, server, auth)

    def get_on_demand_scan_status(
        self,
        *,
        body: OndemandScanStatusRequest | OndemandScanStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetOnDemandScanStatusResponse:
        """Retrieves the status of a specific on-demand scan for a resource.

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
        return unwrap(self._with_raw_response.get_on_demand_scan_status(body=body, request_options=request_options))

    def list_on_demand_scans(
        self,
        *,
        body: OndemandScansRequest | OndemandScansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOnDemandScansResponse:
        """Lists the on-demand scans for a resource.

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
        return unwrap(self._with_raw_response.list_on_demand_scans(body=body, request_options=request_options))

    def start_on_demand_scan(
        self,
        *,
        body: OndemandScanRequest | OndemandScanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartOnDemandScanResponse:
        """Starts an on-demand scan of the specified resource, such as an Amazon Machine Image (AMI).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_on_demand_scan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OndemandWithRawResponse:
        return self._with_raw_response


class AsyncOndemand:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOndemandWithRawResponse(client, server, auth)

    async def get_on_demand_scan_status(
        self,
        *,
        body: OndemandScanStatusRequest | OndemandScanStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetOnDemandScanStatusResponse:
        """Retrieves the status of a specific on-demand scan for a resource.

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
            await self._with_raw_response.get_on_demand_scan_status(body=body, request_options=request_options)
        )

    async def list_on_demand_scans(
        self,
        *,
        body: OndemandScansRequest | OndemandScansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOnDemandScansResponse:
        """Lists the on-demand scans for a resource.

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
        return unwrap(await self._with_raw_response.list_on_demand_scans(body=body, request_options=request_options))

    async def start_on_demand_scan(
        self,
        *,
        body: OndemandScanRequest | OndemandScanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartOnDemandScanResponse:
        """Starts an on-demand scan of the specified resource, such as an Amazon Machine Image (AMI).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_on_demand_scan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOndemandWithRawResponse:
        return self._with_raw_response


class OndemandWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_on_demand_scan_status(
        self,
        *,
        body: OndemandScanStatusRequest | OndemandScanStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetOnDemandScanStatusResponse, GetOnDemandScanStatusErrorBody]:
        """Retrieves the status of a specific on-demand scan for a resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ondemand/scan/status"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OndemandScanStatusRequest | OndemandScanStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetOnDemandScanStatusResponse],
            error_mapper=get_on_demand_scan_status_error_mapper,
            request_options=request_options,
        )

    def list_on_demand_scans(
        self,
        *,
        body: OndemandScansRequest | OndemandScansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOnDemandScansResponse, ListOnDemandScansErrorBody]:
        """Lists the on-demand scans for a resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ondemand/scans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OndemandScansRequest | OndemandScansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOnDemandScansResponse],
            error_mapper=list_on_demand_scans_error_mapper,
            request_options=request_options,
        )

    def start_on_demand_scan(
        self,
        *,
        body: OndemandScanRequest | OndemandScanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOnDemandScanResponse, StartOnDemandScanErrorBody]:
        """Starts an on-demand scan of the specified resource, such as an Amazon Machine Image (AMI).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ondemand/scan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OndemandScanRequest | OndemandScanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartOnDemandScanResponse],
            error_mapper=start_on_demand_scan_error_mapper,
            request_options=request_options,
        )


class AsyncOndemandWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_on_demand_scan_status(
        self,
        *,
        body: OndemandScanStatusRequest | OndemandScanStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetOnDemandScanStatusResponse, GetOnDemandScanStatusErrorBody]:
        """Retrieves the status of a specific on-demand scan for a resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ondemand/scan/status"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OndemandScanStatusRequest | OndemandScanStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetOnDemandScanStatusResponse],
            error_mapper=get_on_demand_scan_status_error_mapper,
            request_options=request_options,
        )

    async def list_on_demand_scans(
        self,
        *,
        body: OndemandScansRequest | OndemandScansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOnDemandScansResponse, ListOnDemandScansErrorBody]:
        """Lists the on-demand scans for a resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ondemand/scans"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OndemandScansRequest | OndemandScansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOnDemandScansResponse],
            error_mapper=list_on_demand_scans_error_mapper,
            request_options=request_options,
        )

    async def start_on_demand_scan(
        self,
        *,
        body: OndemandScanRequest | OndemandScanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOnDemandScanResponse, StartOnDemandScanErrorBody]:
        """Starts an on-demand scan of the specified resource, such as an Amazon Machine Image (AMI).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ondemand/scan"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OndemandScanRequest | OndemandScanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartOnDemandScanResponse],
            error_mapper=start_on_demand_scan_error_mapper,
            request_options=request_options,
        )
