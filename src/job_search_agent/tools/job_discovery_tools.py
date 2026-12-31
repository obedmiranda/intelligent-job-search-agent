from agent_framework import tool

from ..services.job_discovery_service import JobDiscoveryService


class JobDiscoveryTools:

    def __init__(self, service: JobDiscoveryService):
        self._service = service

    @tool(name="discover_jobs",description=( "Search for job opportunities on LinkedIn " "using a search query and a geographic location."))
    def discover_jobs(self, query: str, location: str):
        jobs = self._service.discover_jobs(query,location)
        return jobs
        
        