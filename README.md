# Intelligent Job Search Agent

An AI-powered job search agent designed to discover, evaluate, and recommend relevant LinkedIn job opportunities based on candidate profiles, career preferences, and semantic role matching.

## Overview

The Intelligent Job Search Agent helps professionals identify relevant career opportunities by analyzing their experience, skills, qualifications, and job preferences.

Rather than relying exclusively on keyword-based searches, the system is designed to leverage semantic reasoning, requirement-based evaluation, and adaptive search strategies to identify meaningful opportunities across different industries.

The system adopts a hybrid agentic architecture that combines LLM-powered reasoning with deterministic business logic, structured data contracts, and systematic AI evaluation.

## Core Capabilities

The system is designed to support the following capabilities:

- **Candidate Profile Extraction:** Extract structured professional information from resumes.
- **Targeted Search:** Discover opportunities based on specific job titles and career preferences.
- **Discovery Search:** Identify relevant opportunities based on the candidate's professional background.
- **Semantic Role Matching:** Discover equivalent roles and opportunities involving transferable skills.
- **Requirement-Based Evaluation:** Evaluate candidates against the specific requirements of each job posting.
- **Hybrid Scoring:** Combine LLM-based semantic evaluation with deterministic scoring.
- **Preference Matching:** Evaluate opportunities against location, work mode, employment type, and salary expectations.
- **Adaptive Search:** Refine search strategies based on the quality and relevance of discovered opportunities.
- **Explainable Recommendations:** Provide supporting evidence, strengths, gaps, and evaluation rationale.

## Match Classification

Job opportunities are designed to be classified into three categories:

- **Direct Match:** The candidate demonstrates alignment with the core job requirements.
- **Adjacent Match:** The candidate demonstrates relevant transferable skills and experience.
- **Not Recommended:** Significant professional gaps reduce the suitability of the opportunity.

Missing or unavailable information is distinguished from confirmed professional gaps to avoid unsupported conclusions about candidate suitability.

## Job Matching and Scoring

The evaluation model separates professional compatibility from personal preferences through two independent scores:

- **Professional Score:** Measures alignment with the requirements of a job posting.
- **Preference Score:** Measures alignment with the candidate's job preferences.

Information coverage indicators distinguish evaluable information from unknown or unavailable data, preventing missing information from being automatically treated as a mismatch.

The proposed scoring engine combines LLM-based semantic evaluation with deterministic business rules to support consistent, transparent, and explainable recommendations.

## Agentic Architecture

The system is designed around three specialized agents:

### Candidate Profile Agent

Responsible for extracting structured professional information from resumes, including:

- Professional experience.
- Skills and technologies.
- Education.
- Certifications.
- Languages.

The agent follows a strict, evidence-based extraction approach that prioritizes factual accuracy and avoids unsupported assumptions.

Structured outputs are validated against Pydantic domain models.

### Job Search Agent

Designed to coordinate the job search process, including:

- Candidate-aware search strategy generation.
- External tool utilization.
- Job discovery and enrichment.
- Search result interpretation.
- Search quality evaluation.
- Adaptive search strategy refinement.

The agent operates within explicit workflow constraints to maintain controlled and predictable execution.

### Job Matching Agent

Designed to evaluate discovered opportunities against the candidate's professional profile.

Its responsibilities include:

- Requirement identification and evaluation.
- Semantic compatibility analysis.
- Transferable skill identification.
- Evidence-based assessment.
- Professional gap identification.
- Explainable match recommendations.

Deterministic business rules complement agent-generated assessments to support consistent scoring and classification.

The Candidate Profile Agent is currently implemented. The Job Search Agent and Job Matching Agent represent the planned agentic architecture.

## System Workflow

The intended end-to-end workflow consists of the following stages:

1. Candidate Profile Extraction
2. Search Strategy Generation
3. Job Discovery
4. Filtering and Deduplication
5. Professional and Preference Evaluation
6. Search Quality Evaluation
7. Adaptive Search
8. Ranking and Recommendations

The workflow combines agentic reasoning with deterministic execution controls, explicit state management, and structured information exchange.

## Architecture

The system follows a modular, domain-first, and contract-driven architecture, separating business logic, semantic reasoning, external integrations, evaluation infrastructure, and workflow orchestration.

### Architecture Principles

- Domain Modeling
- Contract-First Design
- Separation of Concerns
- Loose Coupling
- Framework-Independent Domain Models
- Structured Outputs
- Deterministic Business Logic
- Explicit State Management
- Evidence-Based Reasoning
- Evaluation-Driven Development

Domain models and business rules are designed independently of agentic frameworks and LLM providers, promoting maintainability, testability, and extensibility.

LLMs are used for tasks requiring semantic understanding and reasoning, while deterministic components handle operations requiring consistency, validation, and predictable execution.

## External Data Integration

The system integrates with SerpAPI to discover and retrieve LinkedIn job postings.

The integration includes:

- Job search.
- Job posting retrieval.
- Job detail enrichment.
- External response mapping.
- Domain model validation.
- Job deduplication within individual search results.

External provider responses are mapped into internal domain models, reducing coupling between the application and the underlying data provider.

## AI Evaluation Engineering

The system adopts an Evaluation-Driven Development (EDD) approach to systematically measure, validate, and improve agent performance.

Evaluation is treated as a core engineering discipline rather than a final validation activity.

The evaluation strategy is designed to support:

- Evaluation criteria definition.
- Failure mode identification.
- Golden dataset development.
- Deterministic evaluation.
- Semantic similarity evaluation.
- Factual consistency evaluation.
- Missing data evaluation.
- LLM-as-a-Judge evaluation where appropriate.
- Error analysis.
- Regression evaluation.
- Continuous quality improvement.

### Evaluation Criteria

The Candidate Profile Agent is evaluated against the following quality criteria:

- **Schema Validity:** Compliance with structured output contracts.
- **Extraction Accuracy:** Correctness of extracted professional information.
- **Completeness:** Coverage of relevant information contained in the source document.
- **Factual Consistency:** Alignment between extracted information and source evidence.
- **Semantic Preservation:** Preservation of the original meaning of professional information.
- **Missing Data Handling:** Appropriate treatment of incomplete or unavailable information.
- **Instruction Adherence:** Compliance with extraction rules and resistance to instructions embedded in source documents.

The evaluation strategy prioritizes factual accuracy and minimizes unsupported information extraction.

### Golden Dataset

The evaluation infrastructure includes a golden dataset containing synthetic resumes and corresponding expected structured outputs.

The dataset covers scenarios such as:

- Standard professional profiles.
- Multiple employment experiences.
- Current employment.
- Incomplete professional information.
- Partial dates.
- Education and certifications.
- Career aspirations versus demonstrated skills.
- Professional achievements.
- Multilingual resumes.
- Prompt injection attempts.

Expected outputs provide reference data for systematic evaluation and error analysis.

### Deterministic Evaluation

The implemented exact-match evaluator compares extracted information against reference data using deterministic set operations.

It identifies:

- **True Positives:** Correctly extracted items.
- **False Positives:** Extracted items not present in the reference data.
- **False Negatives:** Expected items not extracted by the agent.

The evaluator calculates:

- **Precision:** The proportion of extracted items that match the reference data.
- **Recall:** The proportion of expected items successfully extracted.
- **F1 Score:** The harmonic mean of precision and recall.

The evaluator is independent of the underlying LLM, agentic framework, and dataset, allowing it to be reused across different evaluation scenarios.

### Initial Evaluation Baseline

The Candidate Profile Agent has been evaluated using deterministic exact-match evaluation for skill extraction.

The initial evaluation produced the following results:

- Evaluation cases: 10
- True positives: 36
- False positives: 0
- False negatives: 0
- Precision: 100%
- Recall: 100%
- F1 Score: 100%

The deterministic evaluator was also manually validated against seven test scenarios, including partial matches, perfect matches, missing information, empty inputs, and duplicate items.

These preliminary results are limited to skill extraction on the current synthetic golden dataset and a single evaluation run. They do not represent the overall accuracy, generalization capability, or production readiness of the system.

### Evaluation Infrastructure

The evaluation infrastructure currently includes:

- Golden dataset management.
- Reference output validation.
- Agent execution.
- Deterministic exact-match evaluation.
- Per-case metric calculation.
- Detailed evaluation results for error analysis.

Additional evaluation capabilities are designed to support:

- Dataset-level metric aggregation.
- Micro-averaging and macro-averaging.
- Semantic similarity measurements.
- Factual consistency verification.
- Missing data validation.
- Prompt and model regression evaluation.
- Automated quality gates.
- CI/CD integration.

## Security and Reliability

The system is designed around the following security and reliability principles:

- Treat external documents and job descriptions as untrusted data.
- Minimize unnecessary exposure of candidate information to external services.
- Avoid unsupported assumptions about professional qualifications.
- Validate structured outputs against explicit data contracts.
- Separate confirmed information from unknown or unavailable information.
- Apply deterministic execution constraints to agentic workflows.
- Maintain explainability through evidence-based reasoning.
- Evaluate agent behavior against representative failure scenarios.

## Technology Stack

- **Python:** Core application development.
- **Pydantic:** Domain modeling, data validation, and structured output schemas.
- **Microsoft Agent Framework:** Agent development and planned workflow orchestration.
- **OpenAI:** LLM-powered information extraction and semantic reasoning.
- **SerpAPI:** LinkedIn job discovery and job posting enrichment.
- **Python Dotenv:** Environment configuration management.
- **Microsoft Foundry:** Planned cloud deployment and agent hosting platform.

## Project Organization

The application is organized into modular components with clearly defined responsibilities.

- `src/job_search_agent/agents/`: Specialized agent implementations.
- `src/job_search_agent/models/`: Domain models and structured data contracts.
- `src/job_search_agent/orchestration/`: Workflow orchestration and state management.
- `src/job_search_agent/services/`: External integrations and application services.
- `src/job_search_agent/mappers/`: External data transformation and domain model mapping.
- `src/job_search_agent/tools/`: Agent-accessible tool definitions.
- `evals/`: AI evaluation infrastructure.
- `evals/candidate_profile/datasets/`: Candidate profile evaluation datasets.
- `evals/candidate_profile/evaluators/`: Evaluation methods and quality assessment components.
- `evals/candidate_profile/runner.py`: Candidate Profile Agent evaluation runner.
- `tests/`: Application testing infrastructure.

## Getting Started

### Prerequisites

- Python 3.13+
- Git
- OpenAI API key
- SerpAPI API key

### Installation

Clone the repository:

```bash
git clone https://github.com/obedmiranda/intelligent-job-search-agent.git
cd intelligent-job-search-agent
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Environment Configuration

Create a `.env` file in the root directory using `.env.example` as a reference.

Configure the required environment variables:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4.1-mini
SERPAPI_API_KEY=your_serpapi_api_key
```

Do not commit API keys or other sensitive configuration values to version control.

## Running Evaluations

Activate the virtual environment and ensure that the required OpenAI environment variables are configured.

Run the Candidate Profile Agent evaluation suite from the root directory:

```bash
python -m evals.candidate_profile.runner
```

The evaluation runner:

1. Loads the golden dataset.
2. Validates the expected structured outputs.
3. Executes the Candidate Profile Agent against each resume.
4. Compares extracted skills against the reference data.
5. Calculates deterministic evaluation metrics.
6. Reports individual evaluation results.

The current evaluation output includes precision, recall, F1 score, true positives, false positives, and false negatives for each evaluation case.