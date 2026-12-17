# ADR-0001: Agentic Framework Selection

## Status

Accepted

## Context

The Intelligent Job Search Agent requires an agentic framework capable of supporting structured outputs, tool integration, state management, workflow orchestration, and adaptive search.

The application follows a framework-agnostic domain architecture, separating business logic and data contracts from agent execution.

## Decision

Microsoft Agent Framework will be used as the primary agentic development and orchestration framework.

Microsoft Foundry Hosted Agents has been selected as the target cloud deployment platform.

## Alternatives Considered

- LangGraph
- Google Agent Development Kit (ADK)
- OpenAI Agents SDK
- Custom Python orchestration

## Rationale

- Support for agent and workflow orchestration.
- Integration with the Microsoft AI ecosystem.
- Support for tool calling and state management.
- Observability and evaluation capabilities.
- Integration with Microsoft Foundry.
- Support for local development and managed cloud deployment.

## Consequences

- Domain models and business logic will remain independent of the selected framework.
- Framework-specific implementations will be isolated within the agent and orchestration layers.
- Initial development and testing will be performed locally.
- Cloud deployment will be introduced after validating the core application capabilities.
- Hosting compatibility, service availability, and operational costs must be validated before deployment.