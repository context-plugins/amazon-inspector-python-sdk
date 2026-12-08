<!-- Generated file — do not edit; regenerated with the SDK. -->

# UsageApi — operations

Accessor: `client.usage_api` · Source: `amazon_inspector/apis/usage_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.usage_api.list_usage_totals

- **Route**: `POST /usage/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_usage_totals(*, body: UsageListRequest | UsageListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListUsageTotalsResponse`
- **Returns (raw)**: `ApiResult[ListUsageTotalsResponse, ListUsageTotalsErrorBody]`
- **Error**: `ListUsageTotalsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UsageListRequest` | `amazon_inspector/models/usage_list_request.py` |
| `UsageListRequestDict` | `amazon_inspector/models/usage_list_request.py` |
| `ListUsageTotalsResponse` | `amazon_inspector/models/list_usage_totals_response.py` |
| `ListUsageTotalsErrorBody` | `amazon_inspector/errors/list_usage_totals_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

