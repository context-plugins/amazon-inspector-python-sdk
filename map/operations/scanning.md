<!-- Generated file — do not edit; regenerated with the SDK. -->

# Scanning — operations

Accessor: `client.scanning` · Source: `amazon_inspector/apis/scanning.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scanning.disable2

- **Route**: `POST /disable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable2(*, body: DisableRequest | DisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DisableResponse`
- **Returns (raw)**: `ApiResult[DisableResponse, Disable2ErrorBody]`
- **Error**: `Disable2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisableRequest` | `amazon_inspector/models/disable_request.py` |
| `DisableRequestDict` | `amazon_inspector/models/disable_request.py` |
| `DisableResponse` | `amazon_inspector/models/disable_response.py` |
| `Disable2ErrorBody` | `amazon_inspector/errors/disable2_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.scanning.enable2

- **Route**: `POST /enable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable2(*, body: EnableRequest | EnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EnableResponse`
- **Returns (raw)**: `ApiResult[EnableResponse, Enable2ErrorBody]`
- **Error**: `Enable2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnableRequest` | `amazon_inspector/models/enable_request.py` |
| `EnableRequestDict` | `amazon_inspector/models/enable_request.py` |
| `EnableResponse` | `amazon_inspector/models/enable_response.py` |
| `Enable2ErrorBody` | `amazon_inspector/errors/enable2_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

