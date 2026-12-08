<!-- Generated file — do not edit; regenerated with the SDK. -->

# Codesnippet — operations

Accessor: `client.codesnippet` · Source: `amazon_inspector/apis/codesnippet.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.codesnippet.batch_get_code_snippet

- **Route**: `POST /codesnippet/batchget`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_code_snippet(*, body: CodesnippetBatchgetRequest | CodesnippetBatchgetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetCodeSnippetResponse`
- **Returns (raw)**: `ApiResult[BatchGetCodeSnippetResponse, BatchGetCodeSnippetErrorBody]`
- **Error**: `BatchGetCodeSnippetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodesnippetBatchgetRequest` | `amazon_inspector/models/codesnippet_batchget_request.py` |
| `CodesnippetBatchgetRequestDict` | `amazon_inspector/models/codesnippet_batchget_request.py` |
| `BatchGetCodeSnippetResponse` | `amazon_inspector/models/batch_get_code_snippet_response.py` |
| `BatchGetCodeSnippetErrorBody` | `amazon_inspector/errors/batch_get_code_snippet_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

