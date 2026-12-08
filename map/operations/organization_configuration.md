<!-- Generated file — do not edit; regenerated with the SDK. -->

# OrganizationConfiguration — operations

Accessor: `client.organization_configuration` · Source: `amazon_inspector/apis/organization_configuration.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.organization_configuration.describe_organization_configuration

- **Route**: `POST /organizationconfiguration/describe`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_organization_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DescribeOrganizationConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeOrganizationConfigurationResponse, DescribeOrganizationConfigurationErrorBody]`
- **Error**: `DescribeOrganizationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeOrganizationConfigurationResponse` | `amazon_inspector/models/describe_organization_configuration_response.py` |
| `DescribeOrganizationConfigurationErrorBody` | `amazon_inspector/errors/describe_organization_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.organization_configuration.update_organization_configuration

- **Route**: `POST /organizationconfiguration/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_organization_configuration(*, body: UpdateOrganizationConfigurationResponse | UpdateOrganizationConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateOrganizationConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateOrganizationConfigurationResponse, UpdateOrganizationConfigurationErrorBody]`
- **Error**: `UpdateOrganizationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateOrganizationConfigurationResponse` | `amazon_inspector/models/update_organization_configuration_response.py` |
| `UpdateOrganizationConfigurationResponseDict` | `amazon_inspector/models/update_organization_configuration_response.py` |
| `UpdateOrganizationConfigurationErrorBody` | `amazon_inspector/errors/update_organization_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

