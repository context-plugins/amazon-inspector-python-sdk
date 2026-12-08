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
from ..errors.batch_get_code_snippet_error import BatchGetCodeSnippetErrorBody, batch_get_code_snippet_error_mapper
from ..models.batch_get_code_snippet_response import BatchGetCodeSnippetResponse
from ..models.codesnippet_batchget_request import CodesnippetBatchgetRequest, CodesnippetBatchgetRequestDict
from ..server.server import Server


class Codesnippet:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CodesnippetWithRawResponse(client, server, auth)

    def batch_get_code_snippet(
        self,
        *,
        body: CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetCodeSnippetResponse:
        """Retrieves code snippets from findings that Amazon Inspector detected code vulnerabilities in.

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
        return unwrap(self._with_raw_response.batch_get_code_snippet(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CodesnippetWithRawResponse:
        return self._with_raw_response


class AsyncCodesnippet:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCodesnippetWithRawResponse(client, server, auth)

    async def batch_get_code_snippet(
        self,
        *,
        body: CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetCodeSnippetResponse:
        """Retrieves code snippets from findings that Amazon Inspector detected code vulnerabilities in.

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
        return unwrap(await self._with_raw_response.batch_get_code_snippet(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCodesnippetWithRawResponse:
        return self._with_raw_response


class CodesnippetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_code_snippet(
        self,
        *,
        body: CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetCodeSnippetResponse, BatchGetCodeSnippetErrorBody]:
        """Retrieves code snippets from findings that Amazon Inspector detected code vulnerabilities in.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesnippet/batchget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetCodeSnippetResponse],
            error_mapper=batch_get_code_snippet_error_mapper,
            request_options=request_options,
        )


class AsyncCodesnippetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_code_snippet(
        self,
        *,
        body: CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetCodeSnippetResponse, BatchGetCodeSnippetErrorBody]:
        """Retrieves code snippets from findings that Amazon Inspector detected code vulnerabilities in.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/codesnippet/batchget"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetCodeSnippetResponse],
            error_mapper=batch_get_code_snippet_error_mapper,
            request_options=request_options,
        )
