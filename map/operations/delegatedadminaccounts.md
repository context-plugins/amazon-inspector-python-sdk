<!-- Generated file — do not edit; regenerated with the SDK. -->

# Delegatedadminaccounts — operations

Accessor: `client.delegatedadminaccounts` · Source: `amazon_inspector/apis/delegatedadminaccounts.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.delegatedadminaccounts.disable_delegated_admin_account

- **Route**: `POST /delegatedadminaccounts/disable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_delegated_admin_account(*, body: DelegatedadminaccountsDisableRequest | DelegatedadminaccountsDisableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DisableDelegatedAdminAccountResponse`
- **Returns (raw)**: `ApiResult[DisableDelegatedAdminAccountResponse, DisableDelegatedAdminAccountErrorBody]`
- **Error**: `DisableDelegatedAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DelegatedadminaccountsDisableRequest` | `amazon_inspector/models/delegatedadminaccounts_disable_request.py` |
| `DelegatedadminaccountsDisableRequestDict` | `amazon_inspector/models/delegatedadminaccounts_disable_request.py` |
| `DisableDelegatedAdminAccountResponse` | `amazon_inspector/models/disable_delegated_admin_account_response.py` |
| `DisableDelegatedAdminAccountErrorBody` | `amazon_inspector/errors/disable_delegated_admin_account_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.delegatedadminaccounts.enable_delegated_admin_account

- **Route**: `POST /delegatedadminaccounts/enable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_delegated_admin_account(*, body: DelegatedadminaccountsEnableRequest | DelegatedadminaccountsEnableRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `EnableDelegatedAdminAccountResponse`
- **Returns (raw)**: `ApiResult[EnableDelegatedAdminAccountResponse, EnableDelegatedAdminAccountErrorBody]`
- **Error**: `EnableDelegatedAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DelegatedadminaccountsEnableRequest` | `amazon_inspector/models/delegatedadminaccounts_enable_request.py` |
| `DelegatedadminaccountsEnableRequestDict` | `amazon_inspector/models/delegatedadminaccounts_enable_request.py` |
| `EnableDelegatedAdminAccountResponse` | `amazon_inspector/models/enable_delegated_admin_account_response.py` |
| `EnableDelegatedAdminAccountErrorBody` | `amazon_inspector/errors/enable_delegated_admin_account_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.delegatedadminaccounts.get_delegated_admin_account

- **Route**: `POST /delegatedadminaccounts/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_delegated_admin_account(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetDelegatedAdminAccountResponse`
- **Returns (raw)**: `ApiResult[GetDelegatedAdminAccountResponse, GetDelegatedAdminAccountErrorBody]`
- **Error**: `GetDelegatedAdminAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDelegatedAdminAccountResponse` | `amazon_inspector/models/get_delegated_admin_account_response.py` |
| `GetDelegatedAdminAccountErrorBody` | `amazon_inspector/errors/get_delegated_admin_account_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.delegatedadminaccounts.list_delegated_admin_accounts

- **Route**: `POST /delegatedadminaccounts/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_delegated_admin_accounts(*, body: DelegatedadminaccountsListRequest | DelegatedadminaccountsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListDelegatedAdminAccountsResponse`
- **Returns (raw)**: `ApiResult[ListDelegatedAdminAccountsResponse, ListDelegatedAdminAccountsErrorBody]`
- **Error**: `ListDelegatedAdminAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DelegatedadminaccountsListRequest` | `amazon_inspector/models/delegatedadminaccounts_list_request.py` |
| `DelegatedadminaccountsListRequestDict` | `amazon_inspector/models/delegatedadminaccounts_list_request.py` |
| `ListDelegatedAdminAccountsResponse` | `amazon_inspector/models/list_delegated_admin_accounts_response.py` |
| `ListDelegatedAdminAccountsErrorBody` | `amazon_inspector/errors/list_delegated_admin_accounts_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

