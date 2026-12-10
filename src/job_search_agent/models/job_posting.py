from decimal import Decimal
from typing import Self

from pydantic import BaseModel, Field, HttpUrl, model_validator

from .search_preferences import WorkMode, EmploymentType, SalaryPeriod
from .partial_date import PartialDate


class SalaryRange(BaseModel):
    minimum_amount: Decimal | None = Field(default=None, ge=0)
    maximum_amount: Decimal | None = Field(default=None, ge=0)
    currency: str | None = Field(default=None, min_length=3, max_length=3)
    period: SalaryPeriod | None = None

    @model_validator(mode="after")
    def validate_salary_range(self) -> Self:
        if self.minimum_amount is not None and self.maximum_amount is not None:
            if self.maximum_amount < self.minimum_amount:
                raise ValueError(
                    "Maximum salary cannot be lower than minimum salary."
                )

        return self


class JobPosting(BaseModel):
    job_id: str | None = None
    job_title: str = Field(min_length=1)
    company: str | None = None
    description: str | None = None
    url: HttpUrl
    location: str | None = None
    work_mode: WorkMode | None = None
    employment_type: EmploymentType | None = None
    salary: SalaryRange | None = None
    posted_date: PartialDate | None = None