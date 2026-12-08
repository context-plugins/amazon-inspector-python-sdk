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
from ..errors.create_filter_error import CreateFilterErrorBody, create_filter_error_mapper
from ..errors.delete_filter_error import DeleteFilterErrorBody, delete_filter_error_mapper
from ..errors.list_filters_error import ListFiltersErrorBody, list_filters_error_mapper
from ..errors.update_filter_error import UpdateFilterErrorBody, update_filter_error_mapper
from ..models.create_filter_response import CreateFilterResponse
from ..models.delete_filter_response import DeleteFilterResponse
from ..models.filters_create_request import FiltersCreateRequest, FiltersCreateRequestDict
from ..models.filters_delete_request import FiltersDeleteRequest, FiltersDeleteRequestDict
from ..models.filters_list_request import FiltersListRequest, FiltersListRequestDict
from ..models.filters_update_request import FiltersUpdateRequest, FiltersUpdateRequestDict
from ..models.list_filters_response import ListFiltersResponse
from ..models.update_filter_response import UpdateFilterResponse
from ..server.server import Server


class Filters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FiltersWithRawResponse(client, server, auth)

    def create_filter(
        self,
        *,
        body: FiltersCreateRequest | FiltersCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFilterResponse:
        """Creates a filter resource using specified filter criteria. When the filter action is set to SUPPRESS this
        action creates a suppression rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ValidationException InternalServerException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``BadRequestException |
                ServiceQuotaExceededException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_filter(body=body, request_options=request_options))

    def delete_filter(
        self,
        *,
        body: FiltersDeleteRequest | FiltersDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteFilterResponse:
        """Deletes a filter resource.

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
        return unwrap(self._with_raw_response.delete_filter(body=body, request_options=request_options))

    def list_filters(
        self,
        *,
        body: FiltersListRequest | FiltersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFiltersResponse:
        """Lists the filters associated with your account.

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
        return unwrap(self._with_raw_response.list_filters(body=body, request_options=request_options))

    def update_filter(
        self,
        *,
        body: FiltersUpdateRequest | FiltersUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateFilterResponse:
        """Specifies the action that is to be applied to the findings that match the filter.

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
        return unwrap(self._with_raw_response.update_filter(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FiltersWithRawResponse:
        return self._with_raw_response


class AsyncFilters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFiltersWithRawResponse(client, server, auth)

    async def create_filter(
        self,
        *,
        body: FiltersCreateRequest | FiltersCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFilterResponse:
        """Creates a filter resource using specified filter criteria. When the filter action is set to SUPPRESS this
        action creates a suppression rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ValidationException InternalServerException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``BadRequestException |
                ServiceQuotaExceededException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_filter(body=body, request_options=request_options))

    async def delete_filter(
        self,
        *,
        body: FiltersDeleteRequest | FiltersDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteFilterResponse:
        """Deletes a filter resource.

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
        return unwrap(await self._with_raw_response.delete_filter(body=body, request_options=request_options))

    async def list_filters(
        self,
        *,
        body: FiltersListRequest | FiltersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFiltersResponse:
        """Lists the filters associated with your account.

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
        return unwrap(await self._with_raw_response.list_filters(body=body, request_options=request_options))

    async def update_filter(
        self,
        *,
        body: FiltersUpdateRequest | FiltersUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateFilterResponse:
        """Specifies the action that is to be applied to the findings that match the filter.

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
        return unwrap(await self._with_raw_response.update_filter(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFiltersWithRawResponse:
        return self._with_raw_response


class FiltersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_filter(
        self,
        *,
        body: FiltersCreateRequest | FiltersCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFilterResponse, CreateFilterErrorBody]:
        """Creates a filter resource using specified filter criteria. When the filter action is set to SUPPRESS this
        action creates a suppression rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/filters/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FiltersCreateRequest | FiltersCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFilterResponse],
            error_mapper=create_filter_error_mapper,
            request_options=request_options,
        )

    def delete_filter(
        self,
        *,
        body: FiltersDeleteRequest | FiltersDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteFilterResponse, DeleteFilterErrorBody]:
        """Deletes a filter resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/filters/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FiltersDeleteRequest | FiltersDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteFilterResponse],
            error_mapper=delete_filter_error_mapper,
            request_options=request_options,
        )

    def list_filters(
        self,
        *,
        body: FiltersListRequest | FiltersListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFiltersResponse, ListFiltersErrorBody]:
        """Lists the filters associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/filters/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FiltersListRequest | FiltersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFiltersResponse],
            error_mapper=list_filters_error_mapper,
            request_options=request_options,
        )

    def update_filter(
        self,
        *,
        body: FiltersUpdateRequest | FiltersUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFilterResponse, UpdateFilterErrorBody]:
        """Specifies the action that is to be applied to the findings that match the filter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/filters/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FiltersUpdateRequest | FiltersUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateFilterResponse],
            error_mapper=update_filter_error_mapper,
            request_options=request_options,
        )


class AsyncFiltersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_filter(
        self,
        *,
        body: FiltersCreateRequest | FiltersCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFilterResponse, CreateFilterErrorBody]:
        """Creates a filter resource using specified filter criteria. When the filter action is set to SUPPRESS this
        action creates a suppression rule.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/filters/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FiltersCreateRequest | FiltersCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFilterResponse],
            error_mapper=create_filter_error_mapper,
            request_options=request_options,
        )

    async def delete_filter(
        self,
        *,
        body: FiltersDeleteRequest | FiltersDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteFilterResponse, DeleteFilterErrorBody]:
        """Deletes a filter resource.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/filters/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FiltersDeleteRequest | FiltersDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteFilterResponse],
            error_mapper=delete_filter_error_mapper,
            request_options=request_options,
        )

    async def list_filters(
        self,
        *,
        body: FiltersListRequest | FiltersListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFiltersResponse, ListFiltersErrorBody]:
        """Lists the filters associated with your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/filters/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FiltersListRequest | FiltersListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFiltersResponse],
            error_mapper=list_filters_error_mapper,
            request_options=request_options,
        )

    async def update_filter(
        self,
        *,
        body: FiltersUpdateRequest | FiltersUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateFilterResponse, UpdateFilterErrorBody]:
        """Specifies the action that is to be applied to the findings that match the filter.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/filters/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FiltersUpdateRequest | FiltersUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateFilterResponse],
            error_mapper=update_filter_error_mapper,
            request_options=request_options,
        )
