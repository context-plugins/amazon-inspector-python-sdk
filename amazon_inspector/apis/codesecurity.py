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
from ..errors.batch_associate_code_security_scan_configuration_error import (
    BatchAssociateCodeSecurityScanConfigurationErrorBody,
    batch_associate_code_security_scan_configuration_error_mapper,
)
from ..errors.batch_disassociate_code_security_scan_configuration_error import (
    BatchDisassociateCodeSecurityScanConfigurationErrorBody,
    batch_disassociate_code_security_scan_configuration_error_mapper,
)
from ..errors.create_code_security_integration_error import (
    CreateCodeSecurityIntegrationErrorBody,
    create_code_security_integration_error_mapper,
)
from ..errors.create_code_security_scan_configuration_error import (
    CreateCodeSecurityScanConfigurationErrorBody,
    create_code_security_scan_configuration_error_mapper,
)
from ..errors.delete_code_security_integration_error import (
    DeleteCodeSecurityIntegrationErrorBody,
    delete_code_security_integration_error_mapper,
)
from ..errors.delete_code_security_scan_configuration_error import (
    DeleteCodeSecurityScanConfigurationErrorBody,
    delete_code_security_scan_configuration_error_mapper,
)
from ..errors.get_code_security_integration_error import (
    GetCodeSecurityIntegrationErrorBody,
    get_code_security_integration_error_mapper,
)
from ..errors.get_code_security_scan_configuration_error import (
    GetCodeSecurityScanConfigurationErrorBody,
    get_code_security_scan_configuration_error_mapper,
)
from ..errors.get_code_security_scan_error import GetCodeSecurityScanErrorBody, get_code_security_scan_error_mapper
from ..errors.list_code_security_integrations_error import (
    ListCodeSecurityIntegrationsErrorBody,
    list_code_security_integrations_error_mapper,
)
from ..errors.list_code_security_scan_configuration_associations_error import (
    ListCodeSecurityScanConfigurationAssociationsErrorBody,
    list_code_security_scan_configuration_associations_error_mapper,
)
from ..errors.list_code_security_scan_configurations_error import (
    ListCodeSecurityScanConfigurationsErrorBody,
    list_code_security_scan_configurations_error_mapper,
)
from ..errors.start_code_security_scan_error import (
    StartCodeSecurityScanErrorBody,
    start_code_security_scan_error_mapper,
)
from ..errors.update_code_security_integration_error import (
    UpdateCodeSecurityIntegrationErrorBody,
    update_code_security_integration_error_mapper,
)
from ..errors.update_code_security_scan_configuration_error import (
    UpdateCodeSecurityScanConfigurationErrorBody,
    update_code_security_scan_configuration_error_mapper,
)
from ..models.batch_associate_code_security_scan_configuration_response import (
    BatchAssociateCodeSecurityScanConfigurationResponse,
)
from ..models.batch_disassociate_code_security_scan_configuration_response import (
    BatchDisassociateCodeSecurityScanConfigurationResponse,
)
from ..models.codesecurity_integration_create_request import (
    CodesecurityIntegrationCreateRequest,
    CodesecurityIntegrationCreateRequestDict,
)
from ..models.codesecurity_integration_delete_request import (
    CodesecurityIntegrationDeleteRequest,
    CodesecurityIntegrationDeleteRequestDict,
)
from ..models.codesecurity_integration_get_request import (
    CodesecurityIntegrationGetRequest,
    CodesecurityIntegrationGetRequestDict,
)
from ..models.codesecurity_integration_update_request import (
    CodesecurityIntegrationUpdateRequest,
    CodesecurityIntegrationUpdateRequestDict,
)
from ..models.codesecurity_scan_configuration_associations_list_request import (
    CodesecurityScanConfigurationAssociationsListRequest,
    CodesecurityScanConfigurationAssociationsListRequestDict,
)
from ..models.codesecurity_scan_configuration_batch_associate_request import (
    CodesecurityScanConfigurationBatchAssociateRequest,
    CodesecurityScanConfigurationBatchAssociateRequestDict,
)
from ..models.codesecurity_scan_configuration_batch_disassociate_request import (
    CodesecurityScanConfigurationBatchDisassociateRequest,
    CodesecurityScanConfigurationBatchDisassociateRequestDict,
)
from ..models.codesecurity_scan_configuration_create_request import (
    CodesecurityScanConfigurationCreateRequest,
    CodesecurityScanConfigurationCreateRequestDict,
)
from ..models.codesecurity_scan_configuration_delete_request import (
    CodesecurityScanConfigurationDeleteRequest,
    CodesecurityScanConfigurationDeleteRequestDict,
)
from ..models.codesecurity_scan_configuration_get_request import (
    CodesecurityScanConfigurationGetRequest,
    CodesecurityScanConfigurationGetRequestDict,
)
from ..models.codesecurity_scan_configuration_update_request import (
    CodesecurityScanConfigurationUpdateRequest,
    CodesecurityScanConfigurationUpdateRequestDict,
)
from ..models.codesecurity_scan_get_request import CodesecurityScanGetRequest, CodesecurityScanGetRequestDict
from ..models.codesecurity_scan_start_request import CodesecurityScanStartRequest, CodesecurityScanStartRequestDict
from ..models.create_code_security_integration_response import CreateCodeSecurityIntegrationResponse
from ..models.create_code_security_scan_configuration_response import CreateCodeSecurityScanConfigurationResponse
from ..models.delete_code_security_integration_response import DeleteCodeSecurityIntegrationResponse
from ..models.delete_code_security_scan_configuration_response import DeleteCodeSecurityScanConfigurationResponse
from ..models.get_code_security_integration_response import GetCodeSecurityIntegrationResponse
from ..models.get_code_security_scan_configuration_response import GetCodeSecurityScanConfigurationResponse
from ..models.get_code_security_scan_response import GetCodeSecurityScanResponse
from ..models.list_code_security_integrations_response import ListCodeSecurityIntegrationsResponse
from ..models.list_code_security_scan_configuration_associations_response import (
    ListCodeSecurityScanConfigurationAssociationsResponse,
)
from ..models.list_code_security_scan_configurations_response import ListCodeSecurityScanConfigurationsResponse
from ..models.start_code_security_scan_response import StartCodeSecurityScanResponse
from ..models.update_code_security_integration_response import UpdateCodeSecurityIntegrationResponse
from ..models.update_code_security_scan_configuration_response import UpdateCodeSecurityScanConfigurationResponse
from ..server.server import Server


class Codesecurity:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CodesecurityWithRawResponse(client, server, auth)

    def batch_associate_code_security_scan_configuration(
        self,
        *,
        body: (
            CodesecurityScanConfigurationBatchAssociateRequest
            | CodesecurityScanConfigurationBatchAssociateRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchAssociateCodeSecurityScanConfigurationResponse:
        """Associates multiple code repositories with an Amazon Inspector code security scan configuration.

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
        return unwrap(
            self._with_raw_response.batch_associate_code_security_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    def batch_disassociate_code_security_scan_configuration(
        self,
        *,
        body: (
            CodesecurityScanConfigurationBatchDisassociateRequest
            | CodesecurityScanConfigurationBatchDisassociateRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDisassociateCodeSecurityScanConfigurationResponse:
        """Disassociates multiple code repositories from an Amazon Inspector code security scan configuration.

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
        return unwrap(
            self._with_raw_response.batch_disassociate_code_security_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    def create_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCodeSecurityIntegrationResponse:
        """Creates a code security integration with a source code repository provider. After calling the
        CreateCodeSecurityIntegration operation, you complete authentication and authorization with your provider. Next
        you call the UpdateCodeSecurityIntegration operation to provide the details to complete the integration setup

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
        return unwrap(
            self._with_raw_response.create_code_security_integration(body=body, request_options=request_options)
        )

    def create_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCodeSecurityScanConfigurationResponse:
        """Creates a scan configuration for code security scanning.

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
        return unwrap(
            self._with_raw_response.create_code_security_scan_configuration(body=body, request_options=request_options)
        )

    def delete_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteCodeSecurityIntegrationResponse:
        """Deletes a code security integration.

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
            self._with_raw_response.delete_code_security_integration(body=body, request_options=request_options)
        )

    def delete_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteCodeSecurityScanConfigurationResponse:
        """Deletes a code security scan configuration.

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
            self._with_raw_response.delete_code_security_scan_configuration(body=body, request_options=request_options)
        )

    def get_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCodeSecurityIntegrationResponse:
        """Retrieves information about a code security integration.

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
        return unwrap(self._with_raw_response.get_code_security_integration(body=body, request_options=request_options))

    def get_code_security_scan(
        self,
        *,
        body: CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCodeSecurityScanResponse:
        """Retrieves information about a specific code security scan.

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
        return unwrap(self._with_raw_response.get_code_security_scan(body=body, request_options=request_options))

    def get_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCodeSecurityScanConfigurationResponse:
        """Retrieves information about a code security scan configuration.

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
            self._with_raw_response.get_code_security_scan_configuration(body=body, request_options=request_options)
        )

    def list_code_security_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCodeSecurityIntegrationsResponse:
        """Lists all code security integrations in your account.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request. For subsequent calls, use the NextToken value returned from the
                previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_code_security_integrations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_code_security_scan_configuration_associations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            CodesecurityScanConfigurationAssociationsListRequest
            | CodesecurityScanConfigurationAssociationsListRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCodeSecurityScanConfigurationAssociationsResponse:
        """Lists the associations between code repositories and Amazon Inspector code security scan configurations.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in the response. If your request would return more than
                the maximum the response will return a nextToken value, use this value when you call the action again to
                get the remaining results.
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
            self._with_raw_response.list_code_security_scan_configuration_associations(
                next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    def list_code_security_scan_configurations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCodeSecurityScanConfigurationsResponse:
        """Lists all code security scan configurations in your account.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request. For subsequent calls, use the NextToken value returned from the
                previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_code_security_scan_configurations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_code_security_scan(
        self,
        *,
        body: CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartCodeSecurityScanResponse:
        """Initiates a code security scan on a specified repository.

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
        return unwrap(self._with_raw_response.start_code_security_scan(body=body, request_options=request_options))

    def update_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCodeSecurityIntegrationResponse:
        """Updates an existing code security integration. After calling the CreateCodeSecurityIntegration operation, you
        complete authentication and authorization with your provider. Next you call the UpdateCodeSecurityIntegration
        operation to provide the details to complete the integration setup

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
        return unwrap(
            self._with_raw_response.update_code_security_integration(body=body, request_options=request_options)
        )

    def update_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCodeSecurityScanConfigurationResponse:
        """Updates an existing code security scan configuration.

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
        return unwrap(
            self._with_raw_response.update_code_security_scan_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CodesecurityWithRawResponse:
        return self._with_raw_response


class AsyncCodesecurity:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCodesecurityWithRawResponse(client, server, auth)

    async def batch_associate_code_security_scan_configuration(
        self,
        *,
        body: (
            CodesecurityScanConfigurationBatchAssociateRequest
            | CodesecurityScanConfigurationBatchAssociateRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchAssociateCodeSecurityScanConfigurationResponse:
        """Associates multiple code repositories with an Amazon Inspector code security scan configuration.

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
        return unwrap(
            await self._with_raw_response.batch_associate_code_security_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    async def batch_disassociate_code_security_scan_configuration(
        self,
        *,
        body: (
            CodesecurityScanConfigurationBatchDisassociateRequest
            | CodesecurityScanConfigurationBatchDisassociateRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDisassociateCodeSecurityScanConfigurationResponse:
        """Disassociates multiple code repositories from an Amazon Inspector code security scan configuration.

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
        return unwrap(
            await self._with_raw_response.batch_disassociate_code_security_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    async def create_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCodeSecurityIntegrationResponse:
        """Creates a code security integration with a source code repository provider. After calling the
        CreateCodeSecurityIntegration operation, you complete authentication and authorization with your provider. Next
        you call the UpdateCodeSecurityIntegration operation to provide the details to complete the integration setup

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
        return unwrap(
            await self._with_raw_response.create_code_security_integration(body=body, request_options=request_options)
        )

    async def create_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCodeSecurityScanConfigurationResponse:
        """Creates a scan configuration for code security scanning.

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
        return unwrap(
            await self._with_raw_response.create_code_security_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    async def delete_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteCodeSecurityIntegrationResponse:
        """Deletes a code security integration.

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
            await self._with_raw_response.delete_code_security_integration(body=body, request_options=request_options)
        )

    async def delete_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteCodeSecurityScanConfigurationResponse:
        """Deletes a code security scan configuration.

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
            await self._with_raw_response.delete_code_security_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    async def get_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCodeSecurityIntegrationResponse:
        """Retrieves information about a code security integration.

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
            await self._with_raw_response.get_code_security_integration(body=body, request_options=request_options)
        )

    async def get_code_security_scan(
        self,
        *,
        body: CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCodeSecurityScanResponse:
        """Retrieves information about a specific code security scan.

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
        return unwrap(await self._with_raw_response.get_code_security_scan(body=body, request_options=request_options))

    async def get_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCodeSecurityScanConfigurationResponse:
        """Retrieves information about a code security scan configuration.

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
            await self._with_raw_response.get_code_security_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    async def list_code_security_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCodeSecurityIntegrationsResponse:
        """Lists all code security integrations in your account.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request. For subsequent calls, use the NextToken value returned from the
                previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_code_security_integrations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_code_security_scan_configuration_associations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            CodesecurityScanConfigurationAssociationsListRequest
            | CodesecurityScanConfigurationAssociationsListRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCodeSecurityScanConfigurationAssociationsResponse:
        """Lists the associations between code repositories and Amazon Inspector code security scan configurations.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in the response. If your request would return more than
                the maximum the response will return a nextToken value, use this value when you call the action again to
                get the remaining results.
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
            await self._with_raw_response.list_code_security_scan_configuration_associations(
                next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    async def list_code_security_scan_configurations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCodeSecurityScanConfigurationsResponse:
        """Lists all code security scan configurations in your account.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request. For subsequent calls, use the NextToken value returned from the
                previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_code_security_scan_configurations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_code_security_scan(
        self,
        *,
        body: CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartCodeSecurityScanResponse:
        """Initiates a code security scan on a specified repository.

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
        return unwrap(
            await self._with_raw_response.start_code_security_scan(body=body, request_options=request_options)
        )

    async def update_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCodeSecurityIntegrationResponse:
        """Updates an existing code security integration. After calling the CreateCodeSecurityIntegration operation, you
        complete authentication and authorization with your provider. Next you call the UpdateCodeSecurityIntegration
        operation to provide the details to complete the integration setup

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
        return unwrap(
            await self._with_raw_response.update_code_security_integration(body=body, request_options=request_options)
        )

    async def update_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCodeSecurityScanConfigurationResponse:
        """Updates an existing code security scan configuration.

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
        return unwrap(
            await self._with_raw_response.update_code_security_scan_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCodesecurityWithRawResponse:
        return self._with_raw_response


class CodesecurityWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_associate_code_security_scan_configuration(
        self,
        *,
        body: (
            CodesecurityScanConfigurationBatchAssociateRequest
            | CodesecurityScanConfigurationBatchAssociateRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchAssociateCodeSecurityScanConfigurationResponse, BatchAssociateCodeSecurityScanConfigurationErrorBody
    ]:
        """Associates multiple code repositories with an Amazon Inspector code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/batch/associate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CodesecurityScanConfigurationBatchAssociateRequest
                    | CodesecurityScanConfigurationBatchAssociateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchAssociateCodeSecurityScanConfigurationResponse],
            error_mapper=batch_associate_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    def batch_disassociate_code_security_scan_configuration(
        self,
        *,
        body: (
            CodesecurityScanConfigurationBatchDisassociateRequest
            | CodesecurityScanConfigurationBatchDisassociateRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchDisassociateCodeSecurityScanConfigurationResponse, BatchDisassociateCodeSecurityScanConfigurationErrorBody
    ]:
        """Disassociates multiple code repositories from an Amazon Inspector code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/batch/disassociate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CodesecurityScanConfigurationBatchDisassociateRequest
                    | CodesecurityScanConfigurationBatchDisassociateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDisassociateCodeSecurityScanConfigurationResponse],
            error_mapper=batch_disassociate_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    def create_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCodeSecurityIntegrationResponse, CreateCodeSecurityIntegrationErrorBody]:
        """Creates a code security integration with a source code repository provider. After calling the
        CreateCodeSecurityIntegration operation, you complete authentication and authorization with your provider. Next
        you call the UpdateCodeSecurityIntegration operation to provide the details to complete the integration setup

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCodeSecurityIntegrationResponse],
            error_mapper=create_code_security_integration_error_mapper,
            request_options=request_options,
        )

    def create_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCodeSecurityScanConfigurationResponse, CreateCodeSecurityScanConfigurationErrorBody]:
        """Creates a scan configuration for code security scanning.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCodeSecurityScanConfigurationResponse],
            error_mapper=create_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCodeSecurityIntegrationResponse, DeleteCodeSecurityIntegrationErrorBody]:
        """Deletes a code security integration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCodeSecurityIntegrationResponse],
            error_mapper=delete_code_security_integration_error_mapper,
            request_options=request_options,
        )

    def delete_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCodeSecurityScanConfigurationResponse, DeleteCodeSecurityScanConfigurationErrorBody]:
        """Deletes a code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCodeSecurityScanConfigurationResponse],
            error_mapper=delete_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    def get_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCodeSecurityIntegrationResponse, GetCodeSecurityIntegrationErrorBody]:
        """Retrieves information about a code security integration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCodeSecurityIntegrationResponse],
            error_mapper=get_code_security_integration_error_mapper,
            request_options=request_options,
        )

    def get_code_security_scan(
        self,
        *,
        body: CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCodeSecurityScanResponse, GetCodeSecurityScanErrorBody]:
        """Retrieves information about a specific code security scan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCodeSecurityScanResponse],
            error_mapper=get_code_security_scan_error_mapper,
            request_options=request_options,
        )

    def get_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCodeSecurityScanConfigurationResponse, GetCodeSecurityScanConfigurationErrorBody]:
        """Retrieves information about a code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCodeSecurityScanConfigurationResponse],
            error_mapper=get_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    def list_code_security_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCodeSecurityIntegrationsResponse, ListCodeSecurityIntegrationsErrorBody]:
        """Lists all code security integrations in your account.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request. For subsequent calls, use the NextToken value returned from the
                previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/list"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCodeSecurityIntegrationsResponse],
            error_mapper=list_code_security_integrations_error_mapper,
            request_options=request_options,
        )

    def list_code_security_scan_configuration_associations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            CodesecurityScanConfigurationAssociationsListRequest
            | CodesecurityScanConfigurationAssociationsListRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListCodeSecurityScanConfigurationAssociationsResponse, ListCodeSecurityScanConfigurationAssociationsErrorBody
    ]:
        """Lists the associations between code repositories and Amazon Inspector code security scan configurations.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in the response. If your request would return more than
                the maximum the response will return a nextToken value, use this value when you call the action again to
                get the remaining results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/associations/list"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CodesecurityScanConfigurationAssociationsListRequest
                    | CodesecurityScanConfigurationAssociationsListRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCodeSecurityScanConfigurationAssociationsResponse],
            error_mapper=list_code_security_scan_configuration_associations_error_mapper,
            request_options=request_options,
        )

    def list_code_security_scan_configurations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCodeSecurityScanConfigurationsResponse, ListCodeSecurityScanConfigurationsErrorBody]:
        """Lists all code security scan configurations in your account.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request. For subsequent calls, use the NextToken value returned from the
                previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/list"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCodeSecurityScanConfigurationsResponse],
            error_mapper=list_code_security_scan_configurations_error_mapper,
            request_options=request_options,
        )

    def start_code_security_scan(
        self,
        *,
        body: CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCodeSecurityScanResponse, StartCodeSecurityScanErrorBody]:
        """Initiates a code security scan on a specified repository.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan/start"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartCodeSecurityScanResponse],
            error_mapper=start_code_security_scan_error_mapper,
            request_options=request_options,
        )

    def update_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCodeSecurityIntegrationResponse, UpdateCodeSecurityIntegrationErrorBody]:
        """Updates an existing code security integration. After calling the CreateCodeSecurityIntegration operation, you
        complete authentication and authorization with your provider. Next you call the UpdateCodeSecurityIntegration
        operation to provide the details to complete the integration setup

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCodeSecurityIntegrationResponse],
            error_mapper=update_code_security_integration_error_mapper,
            request_options=request_options,
        )

    def update_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCodeSecurityScanConfigurationResponse, UpdateCodeSecurityScanConfigurationErrorBody]:
        """Updates an existing code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCodeSecurityScanConfigurationResponse],
            error_mapper=update_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncCodesecurityWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_associate_code_security_scan_configuration(
        self,
        *,
        body: (
            CodesecurityScanConfigurationBatchAssociateRequest
            | CodesecurityScanConfigurationBatchAssociateRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchAssociateCodeSecurityScanConfigurationResponse, BatchAssociateCodeSecurityScanConfigurationErrorBody
    ]:
        """Associates multiple code repositories with an Amazon Inspector code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/batch/associate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CodesecurityScanConfigurationBatchAssociateRequest
                    | CodesecurityScanConfigurationBatchAssociateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchAssociateCodeSecurityScanConfigurationResponse],
            error_mapper=batch_associate_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    async def batch_disassociate_code_security_scan_configuration(
        self,
        *,
        body: (
            CodesecurityScanConfigurationBatchDisassociateRequest
            | CodesecurityScanConfigurationBatchDisassociateRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchDisassociateCodeSecurityScanConfigurationResponse, BatchDisassociateCodeSecurityScanConfigurationErrorBody
    ]:
        """Disassociates multiple code repositories from an Amazon Inspector code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/batch/disassociate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CodesecurityScanConfigurationBatchDisassociateRequest
                    | CodesecurityScanConfigurationBatchDisassociateRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDisassociateCodeSecurityScanConfigurationResponse],
            error_mapper=batch_disassociate_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCodeSecurityIntegrationResponse, CreateCodeSecurityIntegrationErrorBody]:
        """Creates a code security integration with a source code repository provider. After calling the
        CreateCodeSecurityIntegration operation, you complete authentication and authorization with your provider. Next
        you call the UpdateCodeSecurityIntegration operation to provide the details to complete the integration setup

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityIntegrationCreateRequest | CodesecurityIntegrationCreateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCodeSecurityIntegrationResponse],
            error_mapper=create_code_security_integration_error_mapper,
            request_options=request_options,
        )

    async def create_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCodeSecurityScanConfigurationResponse, CreateCodeSecurityScanConfigurationErrorBody]:
        """Creates a scan configuration for code security scanning.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CodesecurityScanConfigurationCreateRequest | CodesecurityScanConfigurationCreateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCodeSecurityScanConfigurationResponse],
            error_mapper=create_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCodeSecurityIntegrationResponse, DeleteCodeSecurityIntegrationErrorBody]:
        """Deletes a code security integration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityIntegrationDeleteRequest | CodesecurityIntegrationDeleteRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCodeSecurityIntegrationResponse],
            error_mapper=delete_code_security_integration_error_mapper,
            request_options=request_options,
        )

    async def delete_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteCodeSecurityScanConfigurationResponse, DeleteCodeSecurityScanConfigurationErrorBody]:
        """Deletes a code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CodesecurityScanConfigurationDeleteRequest | CodesecurityScanConfigurationDeleteRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCodeSecurityScanConfigurationResponse],
            error_mapper=delete_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCodeSecurityIntegrationResponse, GetCodeSecurityIntegrationErrorBody]:
        """Retrieves information about a code security integration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityIntegrationGetRequest | CodesecurityIntegrationGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCodeSecurityIntegrationResponse],
            error_mapper=get_code_security_integration_error_mapper,
            request_options=request_options,
        )

    async def get_code_security_scan(
        self,
        *,
        body: CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCodeSecurityScanResponse, GetCodeSecurityScanErrorBody]:
        """Retrieves information about a specific code security scan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityScanGetRequest | CodesecurityScanGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCodeSecurityScanResponse],
            error_mapper=get_code_security_scan_error_mapper,
            request_options=request_options,
        )

    async def get_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCodeSecurityScanConfigurationResponse, GetCodeSecurityScanConfigurationErrorBody]:
        """Retrieves information about a code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CodesecurityScanConfigurationGetRequest | CodesecurityScanConfigurationGetRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCodeSecurityScanConfigurationResponse],
            error_mapper=get_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_code_security_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCodeSecurityIntegrationsResponse, ListCodeSecurityIntegrationsErrorBody]:
        """Lists all code security integrations in your account.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request. For subsequent calls, use the NextToken value returned from the
                previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/list"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCodeSecurityIntegrationsResponse],
            error_mapper=list_code_security_integrations_error_mapper,
            request_options=request_options,
        )

    async def list_code_security_scan_configuration_associations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: (
            CodesecurityScanConfigurationAssociationsListRequest
            | CodesecurityScanConfigurationAssociationsListRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListCodeSecurityScanConfigurationAssociationsResponse, ListCodeSecurityScanConfigurationAssociationsErrorBody
    ]:
        """Lists the associations between code repositories and Amazon Inspector code security scan configurations.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request to a list action. For subsequent calls, use the NextToken value
                returned from the previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in the response. If your request would return more than
                the maximum the response will return a nextToken value, use this value when you call the action again to
                get the remaining results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/associations/list"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CodesecurityScanConfigurationAssociationsListRequest
                    | CodesecurityScanConfigurationAssociationsListRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCodeSecurityScanConfigurationAssociationsResponse],
            error_mapper=list_code_security_scan_configuration_associations_error_mapper,
            request_options=request_options,
        )

    async def list_code_security_scan_configurations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCodeSecurityScanConfigurationsResponse, ListCodeSecurityScanConfigurationsErrorBody]:
        """Lists all code security scan configurations in your account.

        Args:
            next_token: A token to use for paginating results that are returned in the response. Set the value of this
                parameter to null for the first request. For subsequent calls, use the NextToken value returned from the
                previous request to continue listing results after the first page.
            max_results: The maximum number of results to return in a single call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/list"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCodeSecurityScanConfigurationsResponse],
            error_mapper=list_code_security_scan_configurations_error_mapper,
            request_options=request_options,
        )

    async def start_code_security_scan(
        self,
        *,
        body: CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartCodeSecurityScanResponse, StartCodeSecurityScanErrorBody]:
        """Initiates a code security scan on a specified repository.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan/start"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityScanStartRequest | CodesecurityScanStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartCodeSecurityScanResponse],
            error_mapper=start_code_security_scan_error_mapper,
            request_options=request_options,
        )

    async def update_code_security_integration(
        self,
        *,
        body: CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCodeSecurityIntegrationResponse, UpdateCodeSecurityIntegrationErrorBody]:
        """Updates an existing code security integration. After calling the CreateCodeSecurityIntegration operation, you
        complete authentication and authorization with your provider. Next you call the UpdateCodeSecurityIntegration
        operation to provide the details to complete the integration setup

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/integration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesecurityIntegrationUpdateRequest | CodesecurityIntegrationUpdateRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCodeSecurityIntegrationResponse],
            error_mapper=update_code_security_integration_error_mapper,
            request_options=request_options,
        )

    async def update_code_security_scan_configuration(
        self,
        *,
        body: CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCodeSecurityScanConfigurationResponse, UpdateCodeSecurityScanConfigurationErrorBody]:
        """Updates an existing code security scan configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesecurity/scan-configuration/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CodesecurityScanConfigurationUpdateRequest | CodesecurityScanConfigurationUpdateRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCodeSecurityScanConfigurationResponse],
            error_mapper=update_code_security_scan_configuration_error_mapper,
            request_options=request_options,
        )
