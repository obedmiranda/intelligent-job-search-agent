from pydantic import BaseModel, Field


class SearchBudget(BaseModel):
    max_search_calls: int = Field(gt=0)
    search_calls_used: int = Field(default=0, ge=0)