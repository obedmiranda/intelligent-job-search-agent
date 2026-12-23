import serpapi


class SerpApiClient:

    def __init__(self, api_key: str) -> None:
        # Initialize the internal SerpApi client
        self._client = serpapi.Client(api_key=api_key)

    def search_jobs(self, query: str, location: str):
        """Search for LinkedIn job opportunities."""

        params = {
            "engine": "linkedin_jobs",
            "q": query,
            "location": location
        }

        # Execute the search() using the SerpApi SDK
        return self._client.search(params)

    def get_job_details(self, job_id: str):
        """Retrieve detailed information about a LinkedIn job."""

        params = {
            "engine": "linkedin_jobs_listing",
            "job_id": job_id
        }

        # Execute the search() using the SerpApi SDK
        return self._client.search(params)