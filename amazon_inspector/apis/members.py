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
from ..errors.associate_member_error import AssociateMemberErrorBody, associate_member_error_mapper
from ..errors.disassociate_member_error import DisassociateMemberErrorBody, disassociate_member_error_mapper
from ..errors.get_member_error import GetMemberErrorBody, get_member_error_mapper
from ..errors.list_members_error import ListMembersErrorBody, list_members_error_mapper
from ..models.associate_member_response import AssociateMemberResponse
from ..models.disassociate_member_response import DisassociateMemberResponse
from ..models.get_member_response import GetMemberResponse
from ..models.list_members_response import ListMembersResponse
from ..models.members_associate_request import MembersAssociateRequest, MembersAssociateRequestDict
from ..models.members_disassociate_request import MembersDisassociateRequest, MembersDisassociateRequestDict
from ..models.members_get_request import MembersGetRequest, MembersGetRequestDict
from ..models.members_list_request import MembersListRequest, MembersListRequestDict
from ..server.server import Server


class Members:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MembersWithRawResponse(client, server, auth)

    def associate_member(
        self,
        *,
        body: MembersAssociateRequest | MembersAssociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateMemberResponse:
        """Associates an Amazon Web Services account with an Amazon Inspector delegated administrator. An HTTP 200
        response indicates the association was successfully started, but doesn’t indicate whether it was completed. You
        can check if the association completed by using ListMembers for multiple accounts or GetMembers for a single
        account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.associate_member(body=body, request_options=request_options))

    def disassociate_member(
        self,
        *,
        body: MembersDisassociateRequest | MembersDisassociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DisassociateMemberResponse:
        """Disassociates a member account from an Amazon Inspector delegated administrator.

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
        return unwrap(self._with_raw_response.disassociate_member(body=body, request_options=request_options))

    def get_member(
        self,
        *,
        body: MembersGetRequest | MembersGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMemberResponse:
        """Gets member information for your organization.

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
        return unwrap(self._with_raw_response.get_member(body=body, request_options=request_options))

    def list_members(
        self,
        *,
        body: MembersListRequest | MembersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """List members associated with the Amazon Inspector delegated administrator for your organization.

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
        return unwrap(self._with_raw_response.list_members(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MembersWithRawResponse:
        return self._with_raw_response


class AsyncMembers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMembersWithRawResponse(client, server, auth)

    async def associate_member(
        self,
        *,
        body: MembersAssociateRequest | MembersAssociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateMemberResponse:
        """Associates an Amazon Web Services account with an Amazon Inspector delegated administrator. An HTTP 200
        response indicates the association was successfully started, but doesn’t indicate whether it was completed. You
        can check if the association completed by using ListMembers for multiple accounts or GetMembers for a single
        account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                AccessDeniedException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.associate_member(body=body, request_options=request_options))

    async def disassociate_member(
        self,
        *,
        body: MembersDisassociateRequest | MembersDisassociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DisassociateMemberResponse:
        """Disassociates a member account from an Amazon Inspector delegated administrator.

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
        return unwrap(await self._with_raw_response.disassociate_member(body=body, request_options=request_options))

    async def get_member(
        self,
        *,
        body: MembersGetRequest | MembersGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMemberResponse:
        """Gets member information for your organization.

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
        return unwrap(await self._with_raw_response.get_member(body=body, request_options=request_options))

    async def list_members(
        self,
        *,
        body: MembersListRequest | MembersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMembersResponse:
        """List members associated with the Amazon Inspector delegated administrator for your organization.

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
        return unwrap(await self._with_raw_response.list_members(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMembersWithRawResponse:
        return self._with_raw_response


class MembersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_member(
        self,
        *,
        body: MembersAssociateRequest | MembersAssociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateMemberResponse, AssociateMemberErrorBody]:
        """Associates an Amazon Web Services account with an Amazon Inspector delegated administrator. An HTTP 200
        response indicates the association was successfully started, but doesn’t indicate whether it was completed. You
        can check if the association completed by using ListMembers for multiple accounts or GetMembers for a single
        account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/associate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersAssociateRequest | MembersAssociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateMemberResponse],
            error_mapper=associate_member_error_mapper,
            request_options=request_options,
        )

    def disassociate_member(
        self,
        *,
        body: MembersDisassociateRequest | MembersDisassociateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateMemberResponse, DisassociateMemberErrorBody]:
        """Disassociates a member account from an Amazon Inspector delegated administrator.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/disassociate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersDisassociateRequest | MembersDisassociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateMemberResponse],
            error_mapper=disassociate_member_error_mapper,
            request_options=request_options,
        )

    def get_member(
        self,
        *,
        body: MembersGetRequest | MembersGetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemberResponse, GetMemberErrorBody]:
        """Gets member information for your organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersGetRequest | MembersGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMemberResponse],
            error_mapper=get_member_error_mapper,
            request_options=request_options,
        )

    def list_members(
        self,
        *,
        body: MembersListRequest | MembersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembersErrorBody]:
        """List members associated with the Amazon Inspector delegated administrator for your organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersListRequest | MembersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMembersResponse],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )


class AsyncMembersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_member(
        self,
        *,
        body: MembersAssociateRequest | MembersAssociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateMemberResponse, AssociateMemberErrorBody]:
        """Associates an Amazon Web Services account with an Amazon Inspector delegated administrator. An HTTP 200
        response indicates the association was successfully started, but doesn’t indicate whether it was completed. You
        can check if the association completed by using ListMembers for multiple accounts or GetMembers for a single
        account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/associate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersAssociateRequest | MembersAssociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateMemberResponse],
            error_mapper=associate_member_error_mapper,
            request_options=request_options,
        )

    async def disassociate_member(
        self,
        *,
        body: MembersDisassociateRequest | MembersDisassociateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DisassociateMemberResponse, DisassociateMemberErrorBody]:
        """Disassociates a member account from an Amazon Inspector delegated administrator.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/disassociate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersDisassociateRequest | MembersDisassociateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateMemberResponse],
            error_mapper=disassociate_member_error_mapper,
            request_options=request_options,
        )

    async def get_member(
        self,
        *,
        body: MembersGetRequest | MembersGetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemberResponse, GetMemberErrorBody]:
        """Gets member information for your organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/get"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersGetRequest | MembersGetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMemberResponse],
            error_mapper=get_member_error_mapper,
            request_options=request_options,
        )

    async def list_members(
        self,
        *,
        body: MembersListRequest | MembersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMembersResponse, ListMembersErrorBody]:
        """List members associated with the Amazon Inspector delegated administrator for your organization.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/members/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MembersListRequest | MembersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMembersResponse],
            error_mapper=list_members_error_mapper,
            request_options=request_options,
        )
