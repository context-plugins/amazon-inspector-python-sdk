<!-- Generated file — do not edit; regenerated with the SDK. -->

# AssessmentRunApi — operations

Accessor: `client.assessment_run_api` · Source: `amazon_inspector/apis/assessment_run_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.assessment_run_api.delete_assessment_run

- **Route**: `POST /#DeleteAssessmentRun`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def delete_assessment_run(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAssessmentRunErrorBody]`
- **Error**: `DeleteAssessmentRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_inspector/models/enums/x_amz_target.py` |
| `DeleteAssessmentRunErrorBody` | `amazon_inspector/errors/delete_assessment_run_error.py` |

### client.assessment_run_api.describe_assessment_runs

- **Route**: `POST /#DescribeAssessmentRuns`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def describe_assessment_runs(x_amz_target: XAmzTargetDescribeAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAssessmentRunsErrorBody]`
- **Error**: `DescribeAssessmentRunsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAssessmentRunsOrStr` | `amazon_inspector/models/enums/x_amz_target_describe_assessment_runs.py` |
| `DescribeAssessmentRunsErrorBody` | `amazon_inspector/errors/describe_assessment_runs_error.py` |

### client.assessment_run_api.list_assessment_runs

- **Route**: `POST /#ListAssessmentRuns`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_assessment_runs(x_amz_target: XAmzTargetListAssessmentRunsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAssessmentRunsErrorBody]`
- **Error**: `ListAssessmentRunsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAssessmentRunsOrStr` | `amazon_inspector/models/enums/x_amz_target_list_assessment_runs.py` |
| `ListAssessmentRunsErrorBody` | `amazon_inspector/errors/list_assessment_runs_error.py` |

### client.assessment_run_api.start_assessment_run

- **Route**: `POST /#StartAssessmentRun`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def start_assessment_run(x_amz_target: XAmzTargetStartAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartAssessmentRunErrorBody]`
- **Error**: `StartAssessmentRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartAssessmentRunOrStr` | `amazon_inspector/models/enums/x_amz_target_start_assessment_run.py` |
| `StartAssessmentRunErrorBody` | `amazon_inspector/errors/start_assessment_run_error.py` |

### client.assessment_run_api.stop_assessment_run

- **Route**: `POST /#StopAssessmentRun`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def stop_assessment_run(x_amz_target: XAmzTargetStopAssessmentRunOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopAssessmentRunErrorBody]`
- **Error**: `StopAssessmentRunErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopAssessmentRunOrStr` | `amazon_inspector/models/enums/x_amz_target_stop_assessment_run.py` |
| `StopAssessmentRunErrorBody` | `amazon_inspector/errors/stop_assessment_run_error.py` |

