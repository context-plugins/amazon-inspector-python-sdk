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
from ..errors.cancel_sbom_export_error import CancelSbomExportErrorBody, cancel_sbom_export_error_mapper
from ..errors.create_sbom_export_error import CreateSbomExportErrorBody, create_sbom_export_error_mapper
from ..errors.get_sbom_export_error import GetSbomExportErrorBody, get_sbom_export_error_mapper
from ..models.cancel_sbom_export_response import CancelSbomExportResponse
from ..models.create_sbom_export_response import CreateSbomExportResponse
from ..models.get_sbom_export_response import GetSbomExportResponse
from ..models.sbomexport_cancel_request import SbomexportCancelRequest, SbomexportCancelRequestDict
from ..models.sbomexport_create_request import SbomexportCreateRequest, SbomexportCreateRequestDict
from ..models.sbomexport_get_request import SbomexportGetRequest, SbomexportGetRequestDict
from ..server.server import Server


class Sbomexport:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SbomexportWithRawResponse(client, server, auth)

    def cancel_sbom_export(
        self,
        *,
        body: SbomexportCancelRequest | SbomexportCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelSbomExportResponse:
        """Cancels a software bill of materials (SBOM) report.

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
        return unwrap(self._with_raw_response.cancel_sbom_export(body=body, request_options=request_options))

    def create_sbom_export(
        self,
        *,
        body: SbomexportCreateRequest | SbomexportCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSbomExportResponse:
        """Creates a software bill of materials (SBOM) report.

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
        return unwrap(self._with_raw_response.create_sbom_export(body=body, request_options=request_options))

    def get_sbom_export(
        self,
        *,
        body: SbomexportGetRequest | SbomexportGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSbomExportResponse:
        """Gets details of a software bill of materials (SBOM) report.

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
        return unwrap(self._with_raw_response.get_sbom_export(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SbomexportWithRawResponse:
        return self._with_raw_response


class AsyncSbomexport:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSbomexportWithRawResponse(client, server, auth)

    async def cancel_sbom_export(
        self,
        *,
        body: SbomexportCancelRequest | SbomexportCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelSbomExportResponse:
        """Cancels a software bill of materials (SBOM) report.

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
        return unwrap(await self._with_raw_response.cancel_sbom_export(body=body, request_options=request_options))

    async def create_sbom_export(
        self,
        *,
        body: SbomexportCreateRequest | SbomexportCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSbomExportResponse:
        """Creates a software bill of materials (SBOM) report.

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
        return unwrap(await self._with_raw_response.create_sbom_export(body=body, request_options=request_options))

    async def get_sbom_export(
        self,
        *,
        body: SbomexportGetRequest | SbomexportGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSbomExportResponse:
        """Gets details of a software bill of materials (SBOM) report.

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
        return unwrap(await self._with_raw_response.get_sbom_export(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSbomexportWithRawResponse:
        return self._with_raw_response


class SbomexportWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_sbom_export(
        self,
        *,
        body: SbomexportCancelRequest | SbomexportCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelSbomExportResponse, CancelSbomExportErrorBody]:
        """Cancels a software bill of materials (SBOM) report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sbomexport/cancel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SbomexportCancelRequest | SbomexportCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelSbomExportResponse],
            error_mapper=cancel_sbom_export_error_mapper,
            request_options=request_options,
        )

    def create_sbom_export(
        self,
        *,
        body: SbomexportCreateRequest | SbomexportCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSbomExportResponse, CreateSbomExportErrorBody]:
        """Creates a software bill of materials (SBOM) report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sbomexport/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SbomexportCreateRequest | SbomexportCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSbomExportResponse],
            error_mapper=create_sbom_export_error_mapper,
            request_options=request_options,
        )

    def get_sbom_export(
        self,
        *,
        body: SbomexportGetRequest | SbomexportGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSbomExportResponse, GetSbomExportErrorBody]:
        """Gets details of a software bill of materials (SBOM) report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sbomexport/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SbomexportGetRequest | SbomexportGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSbomExportResponse],
            error_mapper=get_sbom_export_error_mapper,
            request_options=request_options,
        )


class AsyncSbomexportWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_sbom_export(
        self,
        *,
        body: SbomexportCancelRequest | SbomexportCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelSbomExportResponse, CancelSbomExportErrorBody]:
        """Cancels a software bill of materials (SBOM) report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sbomexport/cancel"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SbomexportCancelRequest | SbomexportCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelSbomExportResponse],
            error_mapper=cancel_sbom_export_error_mapper,
            request_options=request_options,
        )

    async def create_sbom_export(
        self,
        *,
        body: SbomexportCreateRequest | SbomexportCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSbomExportResponse, CreateSbomExportErrorBody]:
        """Creates a software bill of materials (SBOM) report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sbomexport/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SbomexportCreateRequest | SbomexportCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSbomExportResponse],
            error_mapper=create_sbom_export_error_mapper,
            request_options=request_options,
        )

    async def get_sbom_export(
        self,
        *,
        body: SbomexportGetRequest | SbomexportGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSbomExportResponse, GetSbomExportErrorBody]:
        """Gets details of a software bill of materials (SBOM) report.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/sbomexport/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SbomexportGetRequest | SbomexportGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSbomExportResponse],
            error_mapper=get_sbom_export_error_mapper,
            request_options=request_options,
        )
