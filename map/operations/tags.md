<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_inspector/apis/tags.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.list_tags_for_resource

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_inspector/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_inspector/errors/list_tags_for_resource_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.tags.list_tags_for_resource_inspector2_tags_api

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_tags_for_resource_inspector2_tags_api(x_amz_target: XAmzTargetInspector2TagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceInspector2TagsApiErrorBody]`
- **Error**: `ListTagsForResourceInspector2TagsApiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInspector2TagsApiOrStr` | `amazon_inspector/models/enums/x_amz_target_inspector2_tags_api.py` |
| `ListTagsForResourceInspector2TagsApiErrorBody` | `amazon_inspector/errors/list_tags_for_resource_inspector2_tags_api_error.py` |

### client.tags.set_tags_for_resource

- **Route**: `POST /#SetTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def set_tags_for_resource(x_amz_target: XAmzTargetSetTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetTagsForResourceErrorBody]`
- **Error**: `SetTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetTagsForResourceOrStr` | `amazon_inspector/models/enums/x_amz_target_set_tags_for_resource.py` |
| `SetTagsForResourceErrorBody` | `amazon_inspector/errors/set_tags_for_resource_error.py` |

### client.tags.tag_resource

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_inspector/models/tags_request.py` |
| `TagsRequestDict` | `amazon_inspector/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_inspector/errors/tag_resource_error.py` |
| `BadRequestException` | `amazon_inspector/models/bad_request_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

### client.tags.untag_resource

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_inspector/errors/untag_resource_error.py` |
| `ValidationException` | `amazon_inspector/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_inspector/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_inspector/models/throttling_exception.py` |
| `InternalServerException` | `amazon_inspector/models/internal_server_exception.py` |

