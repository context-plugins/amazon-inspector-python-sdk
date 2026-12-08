<!-- Generated file — do not edit; regenerated with the SDK. -->

# Filters — operations

Accessor: `client.filters` · Source: `amazon_inspector/apis/filters.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.filters.create_filter

- **Route**: `POST /filters/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_filter(*, body: FiltersCreateRequest | FiltersCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateFilterResponse`
- **Returns (raw)**: `ApiResult[CreateFilterResponse, CreateFilterErrorBody]`
- **Error**: `CreateFilterErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FiltersCreateRequest` | `amazon_inspector/models/filters_create_request.py` |
| `FiltersCreateRequestDict` | `amazon_inspector/models/filters_create_request.py` |
| `CreateFilterResponse` | `amazon_inspector/models/create_filter_response.py` |
| `CreateFilterErrorBody` | `amazon_inspector/errors/create_filter_error.py` |
| `BadRequestException` | `amazon_inspector/models/bad_request_exception.py` |
| `ServiceQuotaExceededException` | `amazon_inspector/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.filters.delete_filter

- **Route**: `POST /filters/delete`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_filter(*, body: FiltersDeleteRequest | FiltersDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DeleteFilterResponse`
- **Returns (raw)**: `ApiResult[DeleteFilterResponse, DeleteFilterErrorBody]`
- **Error**: `DeleteFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FiltersDeleteRequest` | `amazon_inspector/models/filters_delete_request.py` |
| `FiltersDeleteRequestDict` | `amazon_inspector/models/filters_delete_request.py` |
| `DeleteFilterResponse` | `amazon_inspector/models/delete_filter_response.py` |
| `DeleteFilterErrorBody` | `amazon_inspector/errors/delete_filter_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.filters.list_filters

- **Route**: `POST /filters/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_filters(*, body: FiltersListRequest | FiltersListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListFiltersResponse`
- **Returns (raw)**: `ApiResult[ListFiltersResponse, ListFiltersErrorBody]`
- **Error**: `ListFiltersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FiltersListRequest` | `amazon_inspector/models/filters_list_request.py` |
| `FiltersListRequestDict` | `amazon_inspector/models/filters_list_request.py` |
| `ListFiltersResponse` | `amazon_inspector/models/list_filters_response.py` |
| `ListFiltersErrorBody` | `amazon_inspector/errors/list_filters_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.filters.update_filter

- **Route**: `POST /filters/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_filter(*, body: FiltersUpdateRequest | FiltersUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateFilterResponse`
- **Returns (raw)**: `ApiResult[UpdateFilterResponse, UpdateFilterErrorBody]`
- **Error**: `UpdateFilterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FiltersUpdateRequest` | `amazon_inspector/models/filters_update_request.py` |
| `FiltersUpdateRequestDict` | `amazon_inspector/models/filters_update_request.py` |
| `UpdateFilterResponse` | `amazon_inspector/models/update_filter_response.py` |
| `UpdateFilterErrorBody` | `amazon_inspector/errors/update_filter_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

