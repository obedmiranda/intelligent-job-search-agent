from pydantic import BaseModel, Field

from .partial_date import PartialDate


class WorkExperience(BaseModel):
    job_title: str
    company: str
    start_date: PartialDate | None = None
    end_date: PartialDate | None = None
    is_current: bool | None = None
    responsibilities: list[str] = Field(default_factory=list)
    achievements: list[str] = Field(default_factory=list)
    technologies: list[str] = Field(default_factory=list)


class Education(BaseModel):
    institution: str
    degree: str | None = None
    field_of_study: str | None = None
    start_date: PartialDate | None = None
    end_date: PartialDate | None = None
    is_completed: bool | None = None


class Certification(BaseModel):
    name: str
    issuing_organization: str | None = None
    issue_date: PartialDate | None = None
    expiration_date: PartialDate | None = None


class Language(BaseModel):
    name: str
    proficiency: str | None = None


class CandidateProfile(BaseModel):
    work_experience: list[WorkExperience] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    education: list[Education] = Field(default_factory=list)
    certifications: list[Certification] = Field(default_factory=list)
    languages: list[Language] = Field(default_factory=list)