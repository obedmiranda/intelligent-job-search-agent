from enum import StrEnum
from decimal import Decimal
from typing import Self

from pydantic import BaseModel, Field, model_validator


class SearchMode(StrEnum):
    TARGETED = "targeted"
    DISCOVERY = "discovery"


class WorkMode(StrEnum):
    REMOTE = "remote"
    HYBRID = "hybrid"
    ON_SITE = "on_site"


class EmploymentType(StrEnum):
    FULL_TIME = "full_time"
    PART_TIME = "part_time"
    CONTRACT = "contract"
    INTERNSHIP = "internship"
    TEMPORARY = "temporary"


class SalaryPeriod(StrEnum):
    HOURLY = "hourly"
    MONTHLY = "monthly"
    YEARLY = "yearly"


class SalaryExpectation(BaseModel):
    minimum_amount: Decimal = Field(gt=0)
    currency: str = Field(min_length=3, max_length=3)
    period: SalaryPeriod


class SearchPreferences(BaseModel):
    search_mode: SearchMode = SearchMode.DISCOVERY
    target_roles: list[str] = Field(default_factory=list)
    locations: list[str] = Field(default_factory=list)
    work_modes: list[WorkMode] = Field(default_factory=list)
    employment_types: list[EmploymentType] = Field(default_factory=list)
    salary_expectation: SalaryExpectation | None = None

    @model_validator(mode="after")
    def validate_search_mode(self) -> Self:
        if self.search_mode == SearchMode.TARGETED:
            if not any(role.strip() for role in self.target_roles):
                raise ValueError(
                    "Targeted search requires at least one target role."
                )

        return self