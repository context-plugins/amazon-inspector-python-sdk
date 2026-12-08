<!-- Generated file — do not edit; regenerated with the SDK. -->

# Configuration — operations

Accessor: `client.configuration` · Source: `amazon_inspector/apis/configuration.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.configuration.get_configuration

- **Route**: `POST /configuration/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_configuration(*, body: ConfigurationGetRequest | ConfigurationGetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetConfigurationResponse, GetConfigurationErrorBody]`
- **Error**: `GetConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationGetRequest` | `amazon_inspector/models/configuration_get_request.py` |
| `ConfigurationGetRequestDict` | `amazon_inspector/models/configuration_get_request.py` |
| `GetConfigurationResponse` | `amazon_inspector/models/get_configuration_response.py` |
| `GetConfigurationErrorBody` | `amazon_inspector/errors/get_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.configuration.update_configuration

- **Route**: `POST /configuration/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_configuration(*, body: ConfigurationUpdateRequest | ConfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateConfigurationErrorBody]`
- **Error**: `UpdateConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationUpdateRequest` | `amazon_inspector/models/configuration_update_request.py` |
| `ConfigurationUpdateRequestDict` | `amazon_inspector/models/configuration_update_request.py` |
| `UpdateConfigurationErrorBody` | `amazon_inspector/errors/update_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ConflictException` | `amazon_inspector/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

