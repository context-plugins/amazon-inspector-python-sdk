from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://inspector2.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultInspector2AssessmentRunApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://inspector.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultInspector2AssessmentRunApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class TertiaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://inspector-scan.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class TertiaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_inspector2_assessment_run_api: DefaultInspector2AssessmentRunApiConfig = Field(
        default_factory=DefaultInspector2AssessmentRunApiConfig
    )
    tertiary: TertiaryConfig = Field(default_factory=TertiaryConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_inspector2_assessment_run_api: NotRequired[DefaultInspector2AssessmentRunApiConfigDict]
    tertiary: NotRequired[TertiaryConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
