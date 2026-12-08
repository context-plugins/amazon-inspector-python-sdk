<!-- Generated file — do not edit; regenerated with the SDK. -->

# AssessmentTargetApi — operations

Accessor: `client.assessment_target_api` · Source: `amazon_inspector/apis/assessment_target_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.assessment_target_api.create_assessment_target

- **Route**: `POST /#CreateAssessmentTarget`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def create_assessment_target(x_amz_target: XAmzTargetInspector2AssessmentTargetApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAssessmentTargetErrorBody]`
- **Error**: `CreateAssessmentTargetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInspector2AssessmentTargetApiOrStr` | `amazon_inspector/models/enums/x_amz_target_inspector2_assessment_target_api.py` |
| `CreateAssessmentTargetErrorBody` | `amazon_inspector/errors/create_assessment_target_error.py` |

### client.assessment_target_api.delete_assessment_target

- **Route**: `POST /#DeleteAssessmentTarget`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def delete_assessment_target(x_amz_target: XAmzTargetDeleteAssessmentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAssessmentTargetErrorBody]`
- **Error**: `DeleteAssessmentTargetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAssessmentTargetOrStr` | `amazon_inspector/models/enums/x_amz_target_delete_assessment_target.py` |
| `DeleteAssessmentTargetErrorBody` | `amazon_inspector/errors/delete_assessment_target_error.py` |

### client.assessment_target_api.describe_assessment_targets

- **Route**: `POST /#DescribeAssessmentTargets`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def describe_assessment_targets(x_amz_target: XAmzTargetDescribeAssessmentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAssessmentTargetsErrorBody]`
- **Error**: `DescribeAssessmentTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAssessmentTargetsOrStr` | `amazon_inspector/models/enums/x_amz_target_describe_assessment_targets.py` |
| `DescribeAssessmentTargetsErrorBody` | `amazon_inspector/errors/describe_assessment_targets_error.py` |

### client.assessment_target_api.list_assessment_targets

- **Route**: `POST /#ListAssessmentTargets`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_assessment_targets(x_amz_target: XAmzTargetListAssessmentTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAssessmentTargetsErrorBody]`
- **Error**: `ListAssessmentTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAssessmentTargetsOrStr` | `amazon_inspector/models/enums/x_amz_target_list_assessment_targets.py` |
| `ListAssessmentTargetsErrorBody` | `amazon_inspector/errors/list_assessment_targets_error.py` |

### client.assessment_target_api.update_assessment_target

- **Route**: `POST /#UpdateAssessmentTarget`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def update_assessment_target(x_amz_target: XAmzTargetUpdateAssessmentTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAssessmentTargetErrorBody]`
- **Error**: `UpdateAssessmentTargetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAssessmentTargetOrStr` | `amazon_inspector/models/enums/x_amz_target_update_assessment_target.py` |
| `UpdateAssessmentTargetErrorBody` | `amazon_inspector/errors/update_assessment_target_error.py` |

