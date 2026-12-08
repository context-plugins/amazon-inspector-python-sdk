<!-- Generated file — do not edit; regenerated with the SDK. -->

# Accountpermissions — operations

Accessor: `client.accountpermissions` · Source: `amazon_inspector/apis/accountpermissions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.accountpermissions.list_account_permissions

- **Route**: `POST /accountpermissions/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_account_permissions(*, body: AccountpermissionsListRequest | AccountpermissionsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAccountPermissionsResponse`
- **Returns (raw)**: `ApiResult[ListAccountPermissionsResponse, ListAccountPermissionsErrorBody]`
- **Error**: `ListAccountPermissionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccountpermissionsListRequest` | `amazon_inspector/models/accountpermissions_list_request.py` |
| `AccountpermissionsListRequestDict` | `amazon_inspector/models/accountpermissions_list_request.py` |
| `ListAccountPermissionsResponse` | `amazon_inspector/models/list_account_permissions_response.py` |
| `ListAccountPermissionsErrorBody` | `amazon_inspector/errors/list_account_permissions_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

