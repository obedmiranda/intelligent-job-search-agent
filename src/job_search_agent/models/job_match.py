from enum import StrEnum

from pydantic import BaseModel, Field

from .job_posting import JobPosting


class RequirementStatus(StrEnum):
    MATCHED = "matched"
    PARTIALLY_MATCHED = "partially_matched"
    NOT_MATCHED = "not_matched"
    UNKNOWN = "unknown"


class RequirementImportance(StrEnum):
    REQUIRED = "required"
    PREFERRED = "preferred"
    UNSPECIFIED = "unspecified"


class RequirementEvaluation(BaseModel):
    requirement: str = Field(min_length=1)
    importance: RequirementImportance
    status: RequirementStatus
    evidence: list[str] = Field(default_factory=list)
    rationale: str = Field(min_length=1)


class PreferenceStatus(StrEnum):
    MATCHED = "matched"
    NOT_MATCHED = "not_matched"
    UNKNOWN = "unknown"


class PreferenceType(StrEnum):
    TARGET_ROLE = "target_role"
    LOCATION = "location"
    WORK_MODE = "work_mode"
    EMPLOYMENT_TYPE = "employment_type"
    SALARY = "salary"


class PreferenceEvaluation(BaseModel):
    preference_type: PreferenceType
    expected: str = Field(min_length=1)
    actual: str | None = None
    status: PreferenceStatus
    rationale: str = Field(min_length=1)


class MatchClassification(StrEnum):
    DIRECT_MATCH = "direct_match"
    ADJACENT_MATCH = "adjacent_match"
    NOT_RECOMMENDED = "not_recommended"


class JobMatch(BaseModel):
    job: JobPosting

    requirement_evaluations: list[RequirementEvaluation] = Field(
        default_factory=list
    )

    preference_evaluations: list[PreferenceEvaluation] = Field(
        default_factory=list
    )

    professional_score: float | None = Field(
        default=None, ge=0, le=100
    )

    preference_score: float | None = Field(
        default=None, ge=0, le=100
    )

    professional_coverage: float | None = Field(
        default=None, ge=0, le=100
    )

    preference_coverage: float | None = Field(
        default=None, ge=0, le=100
    )

    classification: MatchClassification

    strengths: list[str] = Field(default_factory=list)
    gaps: list[str] = Field(default_factory=list)

    rationale: str = Field(min_length=1)