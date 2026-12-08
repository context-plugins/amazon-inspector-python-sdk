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
from ..errors.get_configuration_error import GetConfigurationErrorBody, get_configuration_error_mapper
from ..errors.update_configuration_error import UpdateConfigurationErrorBody, update_configuration_error_mapper
from ..models.configuration_get_request import ConfigurationGetRequest, ConfigurationGetRequestDict
from ..models.configuration_update_request import ConfigurationUpdateRequest, ConfigurationUpdateRequestDict
from ..models.get_configuration_response import GetConfigurationResponse
from ..server.server import Server


class Configuration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfigurationWithRawResponse(client, server, auth)

    def get_configuration(
        self,
        *,
        body: ConfigurationGetRequest | ConfigurationGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConfigurationResponse:
        """Retrieves setting configurations for Amazon Inspector scans. If you specify an accountId, this operation
        returns the scan configuration for that member account. You must be the delegated administrator for the
        specified member account. If you do not specify an accountId, this operation returns your own scan
        configuration.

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
        return unwrap(self._with_raw_response.get_configuration(body=body, request_options=request_options))

    def update_configuration(
        self,
        *,
        body: ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the scan configuration for your Amazon Inspector account. If you don't specify an accountId, this
        operation updates the delegated administrator's configuration and propagates it to member accounts that have not
        been individually configured. If you specify an accountId, this operation updates that member account's
        configuration. Only the delegated administrator can specify an accountId; member accounts cannot call this
        operation.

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
        return unwrap(self._with_raw_response.update_configuration(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ConfigurationWithRawResponse:
        return self._with_raw_response


class AsyncConfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfigurationWithRawResponse(client, server, auth)

    async def get_configuration(
        self,
        *,
        body: ConfigurationGetRequest | ConfigurationGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConfigurationResponse:
        """Retrieves setting configurations for Amazon Inspector scans. If you specify an accountId, this operation
        returns the scan configuration for that member account. You must be the delegated administrator for the
        specified member account. If you do not specify an accountId, this operation returns your own scan
        configuration.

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
        return unwrap(await self._with_raw_response.get_configuration(body=body, request_options=request_options))

    async def update_configuration(
        self,
        *,
        body: ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the scan configuration for your Amazon Inspector account. If you don't specify an accountId, this
        operation updates the delegated administrator's configuration and propagates it to member accounts that have not
        been individually configured. If you specify an accountId, this operation updates that member account's
        configuration. Only the delegated administrator can specify an accountId; member accounts cannot call this
        operation.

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
        return unwrap(await self._with_raw_response.update_configuration(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncConfigurationWithRawResponse:
        return self._with_raw_response


class ConfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_configuration(
        self,
        *,
        body: ConfigurationGetRequest | ConfigurationGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfigurationResponse, GetConfigurationErrorBody]:
        """Retrieves setting configurations for Amazon Inspector scans. If you specify an accountId, this operation
        returns the scan configuration for that member account. You must be the delegated administrator for the
        specified member account. If you do not specify an accountId, this operation returns your own scan
        configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuration/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationGetRequest | ConfigurationGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConfigurationResponse],
            error_mapper=get_configuration_error_mapper,
            request_options=request_options,
        )

    def update_configuration(
        self,
        *,
        body: ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateConfigurationErrorBody]:
        """Updates the scan configuration for your Amazon Inspector account. If you don't specify an accountId, this
        operation updates the delegated administrator's configuration and propagates it to member accounts that have not
        been individually configured. If you specify an accountId, this operation updates that member account's
        configuration. Only the delegated administrator can specify an accountId; member accounts cannot call this
        operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncConfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_configuration(
        self,
        *,
        body: ConfigurationGetRequest | ConfigurationGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConfigurationResponse, GetConfigurationErrorBody]:
        """Retrieves setting configurations for Amazon Inspector scans. If you specify an accountId, this operation
        returns the scan configuration for that member account. You must be the delegated administrator for the
        specified member account. If you do not specify an accountId, this operation returns your own scan
        configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuration/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationGetRequest | ConfigurationGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConfigurationResponse],
            error_mapper=get_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_configuration(
        self,
        *,
        body: ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateConfigurationErrorBody]:
        """Updates the scan configuration for your Amazon Inspector account. If you don't specify an accountId, this
        operation updates the delegated administrator's configuration and propagates it to member accounts that have not
        been individually configured. If you specify an accountId, this operation updates that member account's
        configuration. Only the delegated administrator can specify an accountId; member accounts cannot call this
        operation.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/configuration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_configuration_error_mapper,
            request_options=request_options,
        )
