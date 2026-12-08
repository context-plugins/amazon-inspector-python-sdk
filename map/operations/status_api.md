<!-- Generated file — do not edit; regenerated with the SDK. -->

# StatusApi — operations

Accessor: `client.status_api` · Source: `amazon_inspector/apis/status_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.status_api.batch_get_account_status

- **Route**: `POST /status/batch/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_account_status(*, body: StatusBatchGetRequest | StatusBatchGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetAccountStatusResponse`
- **Returns (raw)**: `ApiResult[BatchGetAccountStatusResponse, BatchGetAccountStatusErrorBody]`
- **Error**: `BatchGetAccountStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusBatchGetRequest` | `amazon_inspector/models/status_batch_get_request.py` |
| `StatusBatchGetRequestDict` | `amazon_inspector/models/status_batch_get_request.py` |
| `BatchGetAccountStatusResponse` | `amazon_inspector/models/batch_get_account_status_response.py` |
| `BatchGetAccountStatusErrorBody` | `amazon_inspector/errors/batch_get_account_status_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

