from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.report_file_format import ReportFileFormatOrStr
from .enums.report_type import ReportTypeOrStr


class GetAssessmentReportRequest(SdkBaseModel):
    assessment_run_arn: str = Field(alias="assessmentRunArn")
    """The ARN that specifies the assessment run for which you want to generate a report."""

    report_file_format: ReportFileFormatOrStr = Field(alias="reportFileFormat")
    """Specifies the file format (html or pdf) of the assessment report that you want to generate."""

    report_type: ReportTypeOrStr = Field(alias="reportType")
    """Specifies the type of the assessment report that you want to generate. There are two types of assessment reports:
    a finding report and a full report. For more information, see Assessment Reports."""


class GetAssessmentReportRequestDict(TypedDict):
    assessment_run_arn: str
    report_file_format: ReportFileFormatOrStr
    report_type: ReportTypeOrStr
