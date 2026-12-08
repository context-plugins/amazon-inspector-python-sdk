<!-- Generated file — do not edit; regenerated with the SDK. -->

# AssessmentTemplateApi — operations

Accessor: `client.assessment_template_api` · Source: `amazon_inspector/apis/assessment_template_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.assessment_template_api.create_assessment_template

- **Route**: `POST /#CreateAssessmentTemplate`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def create_assessment_template(x_amz_target: XAmzTargetInspector2AssessmentTemplateApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAssessmentTemplateErrorBody]`
- **Error**: `CreateAssessmentTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInspector2AssessmentTemplateApiOrStr` | `amazon_inspector/models/enums/x_amz_target_inspector2_assessment_template_api.py` |
| `CreateAssessmentTemplateErrorBody` | `amazon_inspector/errors/create_assessment_template_error.py` |

### client.assessment_template_api.delete_assessment_template

- **Route**: `POST /#DeleteAssessmentTemplate`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def delete_assessment_template(x_amz_target: XAmzTargetDeleteAssessmentTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAssessmentTemplateErrorBody]`
- **Error**: `DeleteAssessmentTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAssessmentTemplateOrStr` | `amazon_inspector/models/enums/x_amz_target_delete_assessment_template.py` |
| `DeleteAssessmentTemplateErrorBody` | `amazon_inspector/errors/delete_assessment_template_error.py` |

### client.assessment_template_api.describe_assessment_templates

- **Route**: `POST /#DescribeAssessmentTemplates`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def describe_assessment_templates(x_amz_target: XAmzTargetDescribeAssessmentTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAssessmentTemplatesErrorBody]`
- **Error**: `DescribeAssessmentTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAssessmentTemplatesOrStr` | `amazon_inspector/models/enums/x_amz_target_describe_assessment_templates.py` |
| `DescribeAssessmentTemplatesErrorBody` | `amazon_inspector/errors/describe_assessment_templates_error.py` |

### client.assessment_template_api.list_assessment_templates

- **Route**: `POST /#ListAssessmentTemplates`
- **Auth**: `sigv4`
- **Server**: `default_inspector2_assessment_run_api`
- **Signature**: `def list_assessment_templates(x_amz_target: XAmzTargetListAssessmentTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAssessmentTemplatesErrorBody]`
- **Error**: `ListAssessmentTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAssessmentTemplatesOrStr` | `amazon_inspector/models/enums/x_amz_target_list_assessment_templates.py` |
| `ListAssessmentTemplatesErrorBody` | `amazon_inspector/errors/list_assessment_templates_error.py` |

