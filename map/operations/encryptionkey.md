<!-- Generated file — do not edit; regenerated with the SDK. -->

# Encryptionkey — operations

Accessor: `client.encryptionkey` · Source: `amazon_inspector/apis/encryptionkey.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.encryptionkey.get_encryption_key

- **Route**: `GET /encryptionkey/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_encryption_key(scan_type: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scan_type`, `resource_type`
- **Params**: `scan_type` — query `scanType` · `resource_type` — query `resourceType`
- **Returns (parsed)**: `GetEncryptionKeyResponse`
- **Returns (raw)**: `ApiResult[GetEncryptionKeyResponse, GetEncryptionKeyErrorBody]`
- **Error**: `GetEncryptionKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEncryptionKeyResponse` | `amazon_inspector/models/get_encryption_key_response.py` |
| `GetEncryptionKeyErrorBody` | `amazon_inspector/errors/get_encryption_key_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.encryptionkey.reset_encryption_key

- **Route**: `PUT /encryptionkey/reset`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_encryption_key(*, body: EncryptionkeyResetRequest | EncryptionkeyResetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ResetEncryptionKeyErrorBody]`
- **Error**: `ResetEncryptionKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EncryptionkeyResetRequest` | `amazon_inspector/models/encryptionkey_reset_request.py` |
| `EncryptionkeyResetRequestDict` | `amazon_inspector/models/encryptionkey_reset_request.py` |
| `ResetEncryptionKeyErrorBody` | `amazon_inspector/errors/reset_encryption_key_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.encryptionkey.update_encryption_key

- **Route**: `PUT /encryptionkey/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_encryption_key(*, body: EncryptionkeyUpdateRequest | EncryptionkeyUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateEncryptionKeyErrorBody]`
- **Error**: `UpdateEncryptionKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EncryptionkeyUpdateRequest` | `amazon_inspector/models/encryptionkey_update_request.py` |
| `EncryptionkeyUpdateRequestDict` | `amazon_inspector/models/encryptionkey_update_request.py` |
| `UpdateEncryptionKeyErrorBody` | `amazon_inspector/errors/update_encryption_key_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

