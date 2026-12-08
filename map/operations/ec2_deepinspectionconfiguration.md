<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ec2Deepinspectionconfiguration — operations

Accessor: `client.ec2_deepinspectionconfiguration` · Source: `amazon_inspector/apis/ec2_deepinspectionconfiguration.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ec2_deepinspectionconfiguration.get_ec2_deep_inspection_configuration

- **Route**: `POST /ec2deepinspectionconfiguration/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ec2_deep_inspection_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetEc2DeepInspectionConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetEc2DeepInspectionConfigurationResponse, GetEc2DeepInspectionConfigurationErrorBody]`
- **Error**: `GetEc2DeepInspectionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEc2DeepInspectionConfigurationResponse` | `amazon_inspector/models/get_ec2_deep_inspection_configuration_response.py` |
| `GetEc2DeepInspectionConfigurationErrorBody` | `amazon_inspector/errors/get_ec2_deep_inspection_configuration_error.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.ec2_deepinspectionconfiguration.update_ec2_deep_inspection_configuration

- **Route**: `POST /ec2deepinspectionconfiguration/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_ec2_deep_inspection_configuration(*, body: Ec2DeepinspectionconfigurationUpdateRequest | Ec2DeepinspectionconfigurationUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `UpdateEc2DeepInspectionConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateEc2DeepInspectionConfigurationResponse, UpdateEc2DeepInspectionConfigurationErrorBody]`
- **Error**: `UpdateEc2DeepInspectionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ec2DeepinspectionconfigurationUpdateRequest` | `amazon_inspector/models/ec2_deepinspectionconfiguration_update_request.py` |
| `Ec2DeepinspectionconfigurationUpdateRequestDict` | `amazon_inspector/models/ec2_deepinspectionconfiguration_update_request.py` |
| `UpdateEc2DeepInspectionConfigurationResponse` | `amazon_inspector/models/update_ec2_deep_inspection_configuration_response.py` |
| `UpdateEc2DeepInspectionConfigurationErrorBody` | `amazon_inspector/errors/update_ec2_deep_inspection_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.ec2_deepinspectionconfiguration.update_org_ec2_deep_inspection_configuration

- **Route**: `POST /ec2deepinspectionconfiguration/org/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_org_ec2_deep_inspection_configuration(*, body: Ec2DeepinspectionconfigurationOrgUpdateRequest | Ec2DeepinspectionconfigurationOrgUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateOrgEc2DeepInspectionConfigurationErrorBody]`
- **Error**: `UpdateOrgEc2DeepInspectionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Ec2DeepinspectionconfigurationOrgUpdateRequest` | `amazon_inspector/models/ec2_deepinspectionconfiguration_org_update_request.py` |
| `Ec2DeepinspectionconfigurationOrgUpdateRequestDict` | `amazon_inspector/models/ec2_deepinspectionconfiguration_org_update_request.py` |
| `UpdateOrgEc2DeepInspectionConfigurationErrorBody` | `amazon_inspector/errors/update_org_ec2_deep_inspection_configuration_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_inspector/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

