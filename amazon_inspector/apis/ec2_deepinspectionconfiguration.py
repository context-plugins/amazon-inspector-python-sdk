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
from ..errors.get_ec2_deep_inspection_configuration_error import (
    GetEc2DeepInspectionConfigurationErrorBody,
    get_ec2_deep_inspection_configuration_error_mapper,
)
from ..errors.update_ec2_deep_inspection_configuration_error import (
    UpdateEc2DeepInspectionConfigurationErrorBody,
    update_ec2_deep_inspection_configuration_error_mapper,
)
from ..errors.update_org_ec2_deep_inspection_configuration_error import (
    UpdateOrgEc2DeepInspectionConfigurationErrorBody,
    update_org_ec2_deep_inspection_configuration_error_mapper,
)
from ..models.ec2_deepinspectionconfiguration_org_update_request import (
    Ec2DeepinspectionconfigurationOrgUpdateRequest,
    Ec2DeepinspectionconfigurationOrgUpdateRequestDict,
)
from ..models.ec2_deepinspectionconfiguration_update_request import (
    Ec2DeepinspectionconfigurationUpdateRequest,
    Ec2DeepinspectionconfigurationUpdateRequestDict,
)
from ..models.get_ec2_deep_inspection_configuration_response import GetEc2DeepInspectionConfigurationResponse
from ..models.update_ec2_deep_inspection_configuration_response import UpdateEc2DeepInspectionConfigurationResponse
from ..server.server import Server


class Ec2Deepinspectionconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Ec2DeepinspectionconfigurationWithRawResponse(client, server, auth)

    def get_ec2_deep_inspection_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEc2DeepInspectionConfigurationResponse:
        """Retrieves the activation status of Amazon Inspector deep inspection and custom paths associated with your
        account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_ec2_deep_inspection_configuration(request_options=request_options))

    def update_ec2_deep_inspection_configuration(
        self,
        *,
        body: (
            Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEc2DeepInspectionConfigurationResponse:
        """Activates, deactivates Amazon Inspector deep inspection, or updates custom paths for your account.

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
            self._with_raw_response.update_ec2_deep_inspection_configuration(body=body, request_options=request_options)
        )

    def update_org_ec2_deep_inspection_configuration(
        self,
        *,
        body: (
            Ec2DeepinspectionconfigurationOrgUpdateRequest | Ec2DeepinspectionconfigurationOrgUpdateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the Amazon Inspector deep inspection custom paths for your organization. You must be an Amazon
        Inspector delegated administrator to use this API.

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
            self._with_raw_response.update_org_ec2_deep_inspection_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Ec2DeepinspectionconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncEc2Deepinspectionconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEc2DeepinspectionconfigurationWithRawResponse(client, server, auth)

    async def get_ec2_deep_inspection_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEc2DeepInspectionConfigurationResponse:
        """Retrieves the activation status of Amazon Inspector deep inspection and custom paths associated with your
        account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_ec2_deep_inspection_configuration(request_options=request_options)
        )

    async def update_ec2_deep_inspection_configuration(
        self,
        *,
        body: (
            Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEc2DeepInspectionConfigurationResponse:
        """Activates, deactivates Amazon Inspector deep inspection, or updates custom paths for your account.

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
            await self._with_raw_response.update_ec2_deep_inspection_configuration(
                body=body, request_options=request_options
            ),
        )

    async def update_org_ec2_deep_inspection_configuration(
        self,
        *,
        body: (
            Ec2DeepinspectionconfigurationOrgUpdateRequest | Ec2DeepinspectionconfigurationOrgUpdateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the Amazon Inspector deep inspection custom paths for your organization. You must be an Amazon
        Inspector delegated administrator to use this API.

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
            await self._with_raw_response.update_org_ec2_deep_inspection_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEc2DeepinspectionconfigurationWithRawResponse:
        return self._with_raw_response


class Ec2DeepinspectionconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_ec2_deep_inspection_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEc2DeepInspectionConfigurationResponse, GetEc2DeepInspectionConfigurationErrorBody]:
        """Retrieves the activation status of Amazon Inspector deep inspection and custom paths associated with your
        account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionconfiguration/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEc2DeepInspectionConfigurationResponse],
            error_mapper=get_ec2_deep_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    def update_ec2_deep_inspection_configuration(
        self,
        *,
        body: (
            Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEc2DeepInspectionConfigurationResponse, UpdateEc2DeepInspectionConfigurationErrorBody]:
        """Activates, deactivates Amazon Inspector deep inspection, or updates custom paths for your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionconfiguration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEc2DeepInspectionConfigurationResponse],
            error_mapper=update_ec2_deep_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    def update_org_ec2_deep_inspection_configuration(
        self,
        *,
        body: (
            Ec2DeepinspectionconfigurationOrgUpdateRequest | Ec2DeepinspectionconfigurationOrgUpdateRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateOrgEc2DeepInspectionConfigurationErrorBody]:
        """Updates the Amazon Inspector deep inspection custom paths for your organization. You must be an Amazon
        Inspector delegated administrator to use this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionconfiguration/org/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    Ec2DeepinspectionconfigurationOrgUpdateRequest
                    | Ec2DeepinspectionconfigurationOrgUpdateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_org_ec2_deep_inspection_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncEc2DeepinspectionconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_ec2_deep_inspection_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEc2DeepInspectionConfigurationResponse, GetEc2DeepInspectionConfigurationErrorBody]:
        """Retrieves the activation status of Amazon Inspector deep inspection and custom paths associated with your
        account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionconfiguration/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEc2DeepInspectionConfigurationResponse],
            error_mapper=get_ec2_deep_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_ec2_deep_inspection_configuration(
        self,
        *,
        body: (
            Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEc2DeepInspectionConfigurationResponse, UpdateEc2DeepInspectionConfigurationErrorBody]:
        """Activates, deactivates Amazon Inspector deep inspection, or updates custom paths for your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionconfiguration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEc2DeepInspectionConfigurationResponse],
            error_mapper=update_ec2_deep_inspection_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_org_ec2_deep_inspection_configuration(
        self,
        *,
        body: (
            Ec2DeepinspectionconfigurationOrgUpdateRequest | Ec2DeepinspectionconfigurationOrgUpdateRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateOrgEc2DeepInspectionConfigurationErrorBody]:
        """Updates the Amazon Inspector deep inspection custom paths for your organization. You must be an Amazon
        Inspector delegated administrator to use this API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ec2deepinspectionconfiguration/org/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    Ec2DeepinspectionconfigurationOrgUpdateRequest
                    | Ec2DeepinspectionconfigurationOrgUpdateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_org_ec2_deep_inspection_configuration_error_mapper,
            request_options=request_options,
        )
