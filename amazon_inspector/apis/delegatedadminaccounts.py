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
from ..errors.disable_delegated_admin_account_error import (
    DisableDelegatedAdminAccountErrorBody,
    disable_delegated_admin_account_error_mapper,
)
from ..errors.enable_delegated_admin_account_error import (
    EnableDelegatedAdminAccountErrorBody,
    enable_delegated_admin_account_error_mapper,
)
from ..errors.get_delegated_admin_account_error import (
    GetDelegatedAdminAccountErrorBody,
    get_delegated_admin_account_error_mapper,
)
from ..errors.list_delegated_admin_accounts_error import (
    ListDelegatedAdminAccountsErrorBody,
    list_delegated_admin_accounts_error_mapper,
)
from ..models.delegatedadminaccounts_disable_request import (
    DelegatedadminaccountsDisableRequest,
    DelegatedadminaccountsDisableRequestDict,
)
from ..models.delegatedadminaccounts_enable_request import (
    DelegatedadminaccountsEnableRequest,
    DelegatedadminaccountsEnableRequestDict,
)
from ..models.delegatedadminaccounts_list_request import (
    DelegatedadminaccountsListRequest,
    DelegatedadminaccountsListRequestDict,
)
from ..models.disable_delegated_admin_account_response import DisableDelegatedAdminAccountResponse
from ..models.enable_delegated_admin_account_response import EnableDelegatedAdminAccountResponse
from ..models.get_delegated_admin_account_response import GetDelegatedAdminAccountResponse
from ..models.list_delegated_admin_accounts_response import ListDelegatedAdminAccountsResponse
from ..server.server import Server


class Delegatedadminaccounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DelegatedadminaccountsWithRawResponse(client, server, auth)

    def disable_delegated_admin_account(
        self,
        *,
        body: DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisableDelegatedAdminAccountResponse:
        """Disables the Amazon Inspector delegated administrator for your organization.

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
            self._with_raw_response.disable_delegated_admin_account(body=body, request_options=request_options)
        )

    def enable_delegated_admin_account(
        self,
        *,
        body: DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EnableDelegatedAdminAccountResponse:
        """Enables the Amazon Inspector delegated administrator for your Organizations organization.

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
            self._with_raw_response.enable_delegated_admin_account(body=body, request_options=request_options)
        )

    def get_delegated_admin_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDelegatedAdminAccountResponse:
        """Retrieves information about the Amazon Inspector delegated administrator for your organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_delegated_admin_account(request_options=request_options))

    def list_delegated_admin_accounts(
        self,
        *,
        body: DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDelegatedAdminAccountsResponse:
        """Lists information about the Amazon Inspector delegated administrator of your organization.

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
        return unwrap(self._with_raw_response.list_delegated_admin_accounts(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DelegatedadminaccountsWithRawResponse:
        return self._with_raw_response


class AsyncDelegatedadminaccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDelegatedadminaccountsWithRawResponse(client, server, auth)

    async def disable_delegated_admin_account(
        self,
        *,
        body: DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisableDelegatedAdminAccountResponse:
        """Disables the Amazon Inspector delegated administrator for your organization.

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
            await self._with_raw_response.disable_delegated_admin_account(body=body, request_options=request_options)
        )

    async def enable_delegated_admin_account(
        self,
        *,
        body: DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EnableDelegatedAdminAccountResponse:
        """Enables the Amazon Inspector delegated administrator for your Organizations organization.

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
            await self._with_raw_response.enable_delegated_admin_account(body=body, request_options=request_options)
        )

    async def get_delegated_admin_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDelegatedAdminAccountResponse:
        """Retrieves information about the Amazon Inspector delegated administrator for your organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_delegated_admin_account(request_options=request_options))

    async def list_delegated_admin_accounts(
        self,
        *,
        body: DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDelegatedAdminAccountsResponse:
        """Lists information about the Amazon Inspector delegated administrator of your organization.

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
            await self._with_raw_response.list_delegated_admin_accounts(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDelegatedadminaccountsWithRawResponse:
        return self._with_raw_response


class DelegatedadminaccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_delegated_admin_account(
        self,
        *,
        body: DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisableDelegatedAdminAccountResponse, DisableDelegatedAdminAccountErrorBody]:
        """Disables the Amazon Inspector delegated administrator for your organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delegatedadminaccounts/disable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisableDelegatedAdminAccountResponse],
            error_mapper=disable_delegated_admin_account_error_mapper,
            request_options=request_options,
        )

    def enable_delegated_admin_account(
        self,
        *,
        body: DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EnableDelegatedAdminAccountResponse, EnableDelegatedAdminAccountErrorBody]:
        """Enables the Amazon Inspector delegated administrator for your Organizations organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delegatedadminaccounts/enable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EnableDelegatedAdminAccountResponse],
            error_mapper=enable_delegated_admin_account_error_mapper,
            request_options=request_options,
        )

    def get_delegated_admin_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDelegatedAdminAccountResponse, GetDelegatedAdminAccountErrorBody]:
        """Retrieves information about the Amazon Inspector delegated administrator for your organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delegatedadminaccounts/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDelegatedAdminAccountResponse],
            error_mapper=get_delegated_admin_account_error_mapper,
            request_options=request_options,
        )

    def list_delegated_admin_accounts(
        self,
        *,
        body: DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDelegatedAdminAccountsResponse, ListDelegatedAdminAccountsErrorBody]:
        """Lists information about the Amazon Inspector delegated administrator of your organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delegatedadminaccounts/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDelegatedAdminAccountsResponse],
            error_mapper=list_delegated_admin_accounts_error_mapper,
            request_options=request_options,
        )


class AsyncDelegatedadminaccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_delegated_admin_account(
        self,
        *,
        body: DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisableDelegatedAdminAccountResponse, DisableDelegatedAdminAccountErrorBody]:
        """Disables the Amazon Inspector delegated administrator for your organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delegatedadminaccounts/disable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisableDelegatedAdminAccountResponse],
            error_mapper=disable_delegated_admin_account_error_mapper,
            request_options=request_options,
        )

    async def enable_delegated_admin_account(
        self,
        *,
        body: DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EnableDelegatedAdminAccountResponse, EnableDelegatedAdminAccountErrorBody]:
        """Enables the Amazon Inspector delegated administrator for your Organizations organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delegatedadminaccounts/enable"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EnableDelegatedAdminAccountResponse],
            error_mapper=enable_delegated_admin_account_error_mapper,
            request_options=request_options,
        )

    async def get_delegated_admin_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDelegatedAdminAccountResponse, GetDelegatedAdminAccountErrorBody]:
        """Retrieves information about the Amazon Inspector delegated administrator for your organization.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delegatedadminaccounts/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDelegatedAdminAccountResponse],
            error_mapper=get_delegated_admin_account_error_mapper,
            request_options=request_options,
        )

    async def list_delegated_admin_accounts(
        self,
        *,
        body: DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDelegatedAdminAccountsResponse, ListDelegatedAdminAccountsErrorBody]:
        """Lists information about the Amazon Inspector delegated administrator of your organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/delegatedadminaccounts/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDelegatedAdminAccountsResponse],
            error_mapper=list_delegated_admin_accounts_error_mapper,
            request_options=request_options,
        )
