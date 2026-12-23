from .serpapi_client import SerpApiClient
from ..mappers.job_mapper import JobMapper
from ..models.job_posting import JobPosting


class JobDiscoveryService:

    def __init__(self, client: SerpApiClient) -> None:
        self._client = client

    def discover_jobs(self, query: str, location: str) -> list[JobPosting]:

        results = self._client.search_jobs(query, location)

        jobs = []
        seen = set()

        for data in results.get("jobs_results", []):
            job = JobMapper.from_search_result(data)

            identifier = job.job_id or str(job.url)

            if identifier not in seen:
                seen.add(identifier)
                jobs.append(job)

        return jobs

    def enrich_job(self, job: JobPosting) -> JobPosting:

        if not job.job_id:
            return job

        results = self._client.get_job_details(job.job_id)

        detailed_job = JobMapper.from_job_details(
            results["job_result"]
        )

        updated_fields = detailed_job.model_dump(
            exclude_none=True
        )

        return JobPosting.model_validate({
            **job.model_dump(),
            **updated_fields
        })