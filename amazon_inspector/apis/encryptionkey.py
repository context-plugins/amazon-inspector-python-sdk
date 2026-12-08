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
from ..errors.get_encryption_key_error import GetEncryptionKeyErrorBody, get_encryption_key_error_mapper
from ..errors.reset_encryption_key_error import ResetEncryptionKeyErrorBody, reset_encryption_key_error_mapper
from ..errors.update_encryption_key_error import UpdateEncryptionKeyErrorBody, update_encryption_key_error_mapper
from ..models.encryptionkey_reset_request import EncryptionkeyResetRequest, EncryptionkeyResetRequestDict
from ..models.encryptionkey_update_request import EncryptionkeyUpdateRequest, EncryptionkeyUpdateRequestDict
from ..models.get_encryption_key_response import GetEncryptionKeyResponse
from ..server.server import Server


class Encryptionkey:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EncryptionkeyWithRawResponse(client, server, auth)

    def get_encryption_key(
        self, scan_type: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEncryptionKeyResponse:
        """Gets an encryption key.

        Args:
            scan_type: The scan type the key encrypts.
            resource_type: The resource type the key encrypts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_encryption_key(scan_type, resource_type, request_options=request_options)
        )

    def reset_encryption_key(
        self,
        *,
        body: EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Resets an encryption key. After the key is reset your resources will be encrypted by an Amazon Web Services
        owned key.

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
        return unwrap(self._with_raw_response.reset_encryption_key(body=body, request_options=request_options))

    def update_encryption_key(
        self,
        *,
        body: EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates an encryption key. A ResourceNotFoundException means that an Amazon Web Services owned key is being
        used for encryption.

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
        return unwrap(self._with_raw_response.update_encryption_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> EncryptionkeyWithRawResponse:
        return self._with_raw_response


class AsyncEncryptionkey:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEncryptionkeyWithRawResponse(client, server, auth)

    async def get_encryption_key(
        self, scan_type: str, resource_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEncryptionKeyResponse:
        """Gets an encryption key.

        Args:
            scan_type: The scan type the key encrypts.
            resource_type: The resource type the key encrypts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_encryption_key(scan_type, resource_type, request_options=request_options)
        )

    async def reset_encryption_key(
        self,
        *,
        body: EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Resets an encryption key. After the key is reset your resources will be encrypted by an Amazon Web Services
        owned key.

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
        return unwrap(await self._with_raw_response.reset_encryption_key(body=body, request_options=request_options))

    async def update_encryption_key(
        self,
        *,
        body: EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates an encryption key. A ResourceNotFoundException means that an Amazon Web Services owned key is being
        used for encryption.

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
        return unwrap(await self._with_raw_response.update_encryption_key(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEncryptionkeyWithRawResponse:
        return self._with_raw_response


class EncryptionkeyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_encryption_key(
        self, scan_type: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEncryptionKeyResponse, GetEncryptionKeyErrorBody]:
        """Gets an encryption key.

        Args:
            scan_type: The scan type the key encrypts.
            resource_type: The resource type the key encrypts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/encryptionkey/get"),
            query_params=[param[str]("scanType", scan_type), param[str]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEncryptionKeyResponse],
            error_mapper=get_encryption_key_error_mapper,
            request_options=request_options,
        )

    def reset_encryption_key(
        self,
        *,
        body: EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ResetEncryptionKeyErrorBody]:
        """Resets an encryption key. After the key is reset your resources will be encrypted by an Amazon Web Services
        owned key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/encryptionkey/reset"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=reset_encryption_key_error_mapper,
            request_options=request_options,
        )

    def update_encryption_key(
        self,
        *,
        body: EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEncryptionKeyErrorBody]:
        """Updates an encryption key. A ResourceNotFoundException means that an Amazon Web Services owned key is being
        used for encryption.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/encryptionkey/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_encryption_key_error_mapper,
            request_options=request_options,
        )


class AsyncEncryptionkeyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_encryption_key(
        self, scan_type: str, resource_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEncryptionKeyResponse, GetEncryptionKeyErrorBody]:
        """Gets an encryption key.

        Args:
            scan_type: The scan type the key encrypts.
            resource_type: The resource type the key encrypts.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/encryptionkey/get"),
            query_params=[param[str]("scanType", scan_type), param[str]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEncryptionKeyResponse],
            error_mapper=get_encryption_key_error_mapper,
            request_options=request_options,
        )

    async def reset_encryption_key(
        self,
        *,
        body: EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ResetEncryptionKeyErrorBody]:
        """Resets an encryption key. After the key is reset your resources will be encrypted by an Amazon Web Services
        owned key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/encryptionkey/reset"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=reset_encryption_key_error_mapper,
            request_options=request_options,
        )

    async def update_encryption_key(
        self,
        *,
        body: EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEncryptionKeyErrorBody]:
        """Updates an encryption key. A ResourceNotFoundException means that an Amazon Web Services owned key is being
        used for encryption.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/encryptionkey/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_encryption_key_error_mapper,
            request_options=request_options,
        )
