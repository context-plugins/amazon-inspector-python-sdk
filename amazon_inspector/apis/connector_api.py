from __future__ import annotations

from typing import Any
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
from ..errors.create_connector_error import CreateConnectorErrorBody, create_connector_error_mapper
from ..errors.delete_connector_error import DeleteConnectorErrorBody, delete_connector_error_mapper
from ..errors.list_connectors_error import ListConnectorsErrorBody, list_connectors_error_mapper
from ..errors.update_connector_error import UpdateConnectorErrorBody, update_connector_error_mapper
from ..models.connector_create_request import ConnectorCreateRequest, ConnectorCreateRequestDict
from ..models.connector_delete_request import ConnectorDeleteRequest, ConnectorDeleteRequestDict
from ..models.connector_list_request import ConnectorListRequest, ConnectorListRequestDict
from ..models.connector_update_request import ConnectorUpdateRequest, ConnectorUpdateRequestDict
from ..models.create_connector_response import CreateConnectorResponse
from ..models.list_connectors_response import ListConnectorsResponse
from ..models.update_connector_response import UpdateConnectorResponse
from ..server.server import Server


class ConnectorApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectorApiWithRawResponse(client, server, auth)

    def create_connector(
        self,
        *,
        body: ConnectorCreateRequest | ConnectorCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConnectorResponse:
        """Creates a connector that links an external cloud provider to Amazon Inspector for vulnerability scanning.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_connector(body=body, request_options=request_options))

    def delete_connector(
        self,
        *,
        body: ConnectorDeleteRequest | ConnectorDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a connector from your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_connector(body=body, request_options=request_options))

    def list_connectors(
        self,
        *,
        body: ConnectorListRequest | ConnectorListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectorsResponse:
        """Lists connectors in your account. Results are paginated. Use the nextToken parameter to retrieve the next
        page of results.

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
        return unwrap(self._with_raw_response.list_connectors(body=body, request_options=request_options))

    def update_connector(
        self,
        *,
        body: ConnectorUpdateRequest | ConnectorUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConnectorResponse:
        """Updates the description or provider-specific configuration details of an existing connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.update_connector(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ConnectorApiWithRawResponse:
        return self._with_raw_response


class AsyncConnectorApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectorApiWithRawResponse(client, server, auth)

    async def create_connector(
        self,
        *,
        body: ConnectorCreateRequest | ConnectorCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConnectorResponse:
        """Creates a connector that links an external cloud provider to Amazon Inspector for vulnerability scanning.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_connector(body=body, request_options=request_options))

    async def delete_connector(
        self,
        *,
        body: ConnectorDeleteRequest | ConnectorDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a connector from your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_connector(body=body, request_options=request_options))

    async def list_connectors(
        self,
        *,
        body: ConnectorListRequest | ConnectorListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectorsResponse:
        """Lists connectors in your account. Results are paginated. Use the nextToken parameter to retrieve the next
        page of results.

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
        return unwrap(await self._with_raw_response.list_connectors(body=body, request_options=request_options))

    async def update_connector(
        self,
        *,
        body: ConnectorUpdateRequest | ConnectorUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConnectorResponse:
        """Updates the description or provider-specific configuration details of an existing connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.update_connector(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncConnectorApiWithRawResponse:
        return self._with_raw_response


class ConnectorApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_connector(
        self,
        *,
        body: ConnectorCreateRequest | ConnectorCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectorResponse, CreateConnectorErrorBody]:
        """Creates a connector that links an external cloud provider to Amazon Inspector for vulnerability scanning.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connector/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorCreateRequest | ConnectorCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConnectorResponse],
            error_mapper=create_connector_error_mapper,
            request_options=request_options,
        )

    def delete_connector(
        self,
        *,
        body: ConnectorDeleteRequest | ConnectorDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConnectorErrorBody]:
        """Deletes a connector from your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connector/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorDeleteRequest | ConnectorDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_connector_error_mapper,
            request_options=request_options,
        )

    def list_connectors(
        self,
        *,
        body: ConnectorListRequest | ConnectorListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]:
        """Lists connectors in your account. Results are paginated. Use the nextToken parameter to retrieve the next
        page of results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connector/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorListRequest | ConnectorListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectorsResponse],
            error_mapper=list_connectors_error_mapper,
            request_options=request_options,
        )

    def update_connector(
        self,
        *,
        body: ConnectorUpdateRequest | ConnectorUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectorResponse, UpdateConnectorErrorBody]:
        """Updates the description or provider-specific configuration details of an existing connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connector/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorUpdateRequest | ConnectorUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConnectorResponse],
            error_mapper=update_connector_error_mapper,
            request_options=request_options,
        )


class AsyncConnectorApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_connector(
        self,
        *,
        body: ConnectorCreateRequest | ConnectorCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectorResponse, CreateConnectorErrorBody]:
        """Creates a connector that links an external cloud provider to Amazon Inspector for vulnerability scanning.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connector/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorCreateRequest | ConnectorCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConnectorResponse],
            error_mapper=create_connector_error_mapper,
            request_options=request_options,
        )

    async def delete_connector(
        self,
        *,
        body: ConnectorDeleteRequest | ConnectorDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteConnectorErrorBody]:
        """Deletes a connector from your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connector/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorDeleteRequest | ConnectorDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_connector_error_mapper,
            request_options=request_options,
        )

    async def list_connectors(
        self,
        *,
        body: ConnectorListRequest | ConnectorListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorsResponse, ListConnectorsErrorBody]:
        """Lists connectors in your account. Results are paginated. Use the nextToken parameter to retrieve the next
        page of results.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connector/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorListRequest | ConnectorListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectorsResponse],
            error_mapper=list_connectors_error_mapper,
            request_options=request_options,
        )

    async def update_connector(
        self,
        *,
        body: ConnectorUpdateRequest | ConnectorUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectorResponse, UpdateConnectorErrorBody]:
        """Updates the description or provider-specific configuration details of an existing connector.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/connector/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConnectorUpdateRequest | ConnectorUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConnectorResponse],
            error_mapper=update_connector_error_mapper,
            request_options=request_options,
        )
