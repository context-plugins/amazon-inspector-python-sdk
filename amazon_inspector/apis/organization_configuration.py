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
from ..errors.describe_organization_configuration_error import (
    DescribeOrganizationConfigurationErrorBody,
    describe_organization_configuration_error_mapper,
)
from ..errors.update_organization_configuration_error import (
    UpdateOrganizationConfigurationErrorBody,
    update_organization_configuration_error_mapper,
)
from ..models.describe_organization_configuration_response import DescribeOrganizationConfigurationResponse
from ..models.update_organization_configuration_response import (
    UpdateOrganizationConfigurationResponse,
    UpdateOrganizationConfigurationResponseDict,
)
from ..server.server import Server


class OrganizationConfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OrganizationConfigurationWithRawResponse(client, server, auth)

    def describe_organization_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeOrganizationConfigurationResponse:
        """Describe Amazon Inspector configuration settings for an Amazon Web Services organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_organization_configuration(request_options=request_options))

    def update_organization_configuration(
        self,
        *,
        body: UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateOrganizationConfigurationResponse:
        """Updates the configurations for your Amazon Inspector organization.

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
            self._with_raw_response.update_organization_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OrganizationConfigurationWithRawResponse:
        return self._with_raw_response


class AsyncOrganizationConfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOrganizationConfigurationWithRawResponse(client, server, auth)

    async def describe_organization_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeOrganizationConfigurationResponse:
        """Describe Amazon Inspector configuration settings for an Amazon Web Services organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organization_configuration(request_options=request_options)
        )

    async def update_organization_configuration(
        self,
        *,
        body: UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateOrganizationConfigurationResponse:
        """Updates the configurations for your Amazon Inspector organization.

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
            await self._with_raw_response.update_organization_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOrganizationConfigurationWithRawResponse:
        return self._with_raw_response


class OrganizationConfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_organization_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]:
        """Describe Amazon Inspector configuration settings for an Amazon Web Services organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/organizationconfiguration/describe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration_error_mapper,
            request_options=request_options,
        )

    def update_organization_configuration(
        self,
        *,
        body: UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateOrganizationConfigurationResponse, UpdateOrganizationConfigurationErrorBody]:
        """Updates the configurations for your Amazon Inspector organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/organizationconfiguration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateOrganizationConfigurationResponse],
            error_mapper=update_organization_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncOrganizationConfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_organization_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]:
        """Describe Amazon Inspector configuration settings for an Amazon Web Services organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/organizationconfiguration/describe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeOrganizationConfigurationResponse],
            error_mapper=describe_organization_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_organization_configuration(
        self,
        *,
        body: UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateOrganizationConfigurationResponse, UpdateOrganizationConfigurationErrorBody]:
        """Updates the configurations for your Amazon Inspector organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/organizationconfiguration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateOrganizationConfigurationResponse],
            error_mapper=update_organization_configuration_error_mapper,
            request_options=request_options,
        )
