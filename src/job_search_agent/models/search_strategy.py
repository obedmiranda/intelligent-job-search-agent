from pydantic import BaseModel, Field


class SearchStrategy(BaseModel):
    job_titles: list[str] = Field(min_length=1)
    keywords: list[str] = Field(default_factory=list)
    rationale: str = Field(min_length=1)