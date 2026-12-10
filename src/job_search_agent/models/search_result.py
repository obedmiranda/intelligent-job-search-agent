from pydantic import BaseModel, Field

from .job_match import JobMatch, MatchClassification
from .search_preferences import SearchPreferences


class SearchResult(BaseModel):
    preferences: SearchPreferences

    matches: list[JobMatch] = Field(default_factory=list)

    total_jobs_discovered: int = Field(default=0, ge=0)

    search_iterations: int = Field(default=0, ge=0)

    summary: str = Field(min_length=1)

    @property
    def total_jobs_evaluated(self) -> int:
        return len(self.matches)

    @property
    def direct_matches(self) -> list[JobMatch]:
        return [
            match for match in self.matches
            if match.classification == MatchClassification.DIRECT_MATCH
        ]

    @property
    def adjacent_matches(self) -> list[JobMatch]:
        return [
            match for match in self.matches
            if match.classification == MatchClassification.ADJACENT_MATCH
        ]

    @property
    def not_recommended(self) -> list[JobMatch]:
        return [
            match for match in self.matches
            if match.classification == MatchClassification.NOT_RECOMMENDED
        ]