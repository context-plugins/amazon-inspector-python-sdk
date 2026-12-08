<!-- Generated file — do not edit; regenerated with the SDK. -->

# FreetrialinfoApi — operations

Accessor: `client.freetrialinfo_api` · Source: `amazon_inspector/apis/freetrialinfo_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.freetrialinfo_api.batch_get_free_trial_info

- **Route**: `POST /freetrialinfo/batchget`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_free_trial_info(*, body: FreetrialinfoBatchgetRequest | FreetrialinfoBatchgetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetFreeTrialInfoResponse`
- **Returns (raw)**: `ApiResult[BatchGetFreeTrialInfoResponse, BatchGetFreeTrialInfoErrorBody]`
- **Error**: `BatchGetFreeTrialInfoErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FreetrialinfoBatchgetRequest` | `amazon_inspector/models/freetrialinfo_batchget_request.py` |
| `FreetrialinfoBatchgetRequestDict` | `amazon_inspector/models/freetrialinfo_batchget_request.py` |
| `BatchGetFreeTrialInfoResponse` | `amazon_inspector/models/batch_get_free_trial_info_response.py` |
| `BatchGetFreeTrialInfoErrorBody` | `amazon_inspector/errors/batch_get_free_trial_info_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

