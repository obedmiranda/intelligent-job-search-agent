from datetime import date

from ..models.job_posting import JobPosting
from ..models.partial_date import PartialDate
from ..models.search_preferences import EmploymentType

class JobMapper:

    @staticmethod
    def _parse_date(value: str | None) -> PartialDate | None:
        if not value:
            return None

        parsed_date = date.fromisoformat(value)

        return PartialDate(
            year=parsed_date.year,
            month=parsed_date.month,
            day=parsed_date.day
        )

    @staticmethod
    def from_search_result(data: dict) -> JobPosting:
        return JobPosting(
            job_id=data.get("job_id"),
            job_title=data["title"],
            company=data.get("company_name"),
            url=data["link"],
            location=data.get("location"),
            posted_date=JobMapper._parse_date(
                data.get("posted_date")
            )
        )


    @staticmethod
    def _parse_employment_type(criteria: list[dict]) -> EmploymentType | None:

        for criterion in criteria:
            if criterion.get("name") == "Employment type":

                value = criterion.get("value")

                if not value:
                    return None

                normalized_value = value.lower().replace("-", "_")

                try:
                    return EmploymentType(normalized_value)
                except ValueError:
                    return None

        return None


    @staticmethod
    def from_job_details(data: dict) -> JobPosting:
        return JobPosting(
            job_id=data.get("job_id"),
            job_title=data["title"],
            company=data.get("company_name"),
            url=data["link"],
            location=data.get("location"),
            description=data.get("description"),
            posted_date=JobMapper._parse_date(
                data.get("posted_date")
            ),
            employment_type=JobMapper._parse_employment_type(
                data.get("job_criteria") or []
            )
        )