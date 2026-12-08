from datetime import date
from pydantic import BaseModel, Field


class WorkExperience(BaseModel):
    job_title: str
    company: str
    start_date: date | None = None
    end_date: date | None = None
    is_current: bool | None = None
    responsibilities: list[str] = Field(default_factory=list)
    achievements: list[str] = Field(default_factory=list)
    technologies: list[str] = Field(default_factory=list)