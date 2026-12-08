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
from ..errors.list_account_permissions_error import (
    ListAccountPermissionsErrorBody,
    list_account_permissions_error_mapper,
)
from ..models.accountpermissions_list_request import AccountpermissionsListRequest, AccountpermissionsListRequestDict
from ..models.list_account_permissions_response import ListAccountPermissionsResponse
from ..server.server import Server


class Accountpermissions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountpermissionsWithRawResponse(client, server, auth)

    def list_account_permissions(
        self,
        *,
        body: AccountpermissionsListRequest | AccountpermissionsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccountPermissionsResponse:
        """Lists the permissions an account has to configure Amazon Inspector. If the account is a member account or
        standalone account with resources managed by an Organizations policy, the operation returns fewer permissions.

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
        return unwrap(self._with_raw_response.list_account_permissions(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AccountpermissionsWithRawResponse:
        return self._with_raw_response


class AsyncAccountpermissions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountpermissionsWithRawResponse(client, server, auth)

    async def list_account_permissions(
        self,
        *,
        body: AccountpermissionsListRequest | AccountpermissionsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccountPermissionsResponse:
        """Lists the permissions an account has to configure Amazon Inspector. If the account is a member account or
        standalone account with resources managed by an Organizations policy, the operation returns fewer permissions.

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
            await self._with_raw_response.list_account_permissions(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAccountpermissionsWithRawResponse:
        return self._with_raw_response


class AccountpermissionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_account_permissions(
        self,
        *,
        body: AccountpermissionsListRequest | AccountpermissionsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountPermissionsResponse, ListAccountPermissionsErrorBody]:
        """Lists the permissions an account has to configure Amazon Inspector. If the account is a member account or
        standalone account with resources managed by an Organizations policy, the operation returns fewer permissions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountpermissions/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountpermissionsListRequest | AccountpermissionsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAccountPermissionsResponse],
            error_mapper=list_account_permissions_error_mapper,
            request_options=request_options,
        )


class AsyncAccountpermissionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_account_permissions(
        self,
        *,
        body: AccountpermissionsListRequest | AccountpermissionsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountPermissionsResponse, ListAccountPermissionsErrorBody]:
        """Lists the permissions an account has to configure Amazon Inspector. If the account is a member account or
        standalone account with resources managed by an Organizations policy, the operation returns fewer permissions.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/accountpermissions/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AccountpermissionsListRequest | AccountpermissionsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAccountPermissionsResponse],
            error_mapper=list_account_permissions_error_mapper,
            request_options=request_options,
        )
