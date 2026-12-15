# Intelligent Job Search Agent

An AI-powered job search agent designed to discover, evaluate, and recommend relevant LinkedIn job opportunities based on candidate profiles, career preferences, and semantic role matching.

## Overview

The Intelligent Job Search Agent helps professionals identify relevant career opportunities by analyzing their experience, skills, qualifications, and job preferences.

Rather than relying exclusively on keyword-based searches, the system is designed to leverage semantic reasoning, requirement-based evaluation, and adaptive search strategies to identify meaningful opportunities across different industries.

## Core Capabilities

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

| Classification | Description |
|---|---|
| Direct Match | The candidate demonstrates alignment with the core job requirements. |
| Adjacent Match | The candidate demonstrates relevant transferable skills and experience. |
| Not Recommended | Significant professional gaps reduce the suitability of the opportunity. |

## Evaluation Approach

The evaluation model separates professional compatibility from personal preferences through two independent scores:

- **Professional Score:** Measures alignment with the requirements of a job posting.
- **Preference Score:** Measures alignment with the candidate's job preferences.

Information coverage indicators distinguish evaluable information from unknown or unavailable data, preventing missing information from being automatically treated as a mismatch.

The proposed scoring engine combines LLM-based semantic evaluation with deterministic business rules to support consistent, transparent, and explainable recommendations.

## System Workflow

1. Candidate Profile Extraction
2. Search Strategy Generation
3. Job Discovery
4. Filtering and Deduplication
5. Professional and Preference Evaluation
6. Search Quality Evaluation
7. Adaptive Search
8. Ranking and Recommendations

## Architecture

The system follows a modular, domain-first, and contract-driven architecture, separating business logic, semantic reasoning, external integrations, and workflow orchestration.

### Architecture Principles

- Domain Modeling
- Contract-First Design
- Separation of Concerns
- Loose Coupling
- Framework-Agnostic Design
- Structured Outputs
- Deterministic Business Logic
- Explicit State Management
- Evidence-Based Evaluation

Domain models and business rules are designed independently of agentic frameworks and LLM providers, promoting maintainability, testability, and extensibility.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pydantic | Data modeling, validation, and structured schemas |

## Project Structure

```text
intelligent-job-search-agent/
├── src/
│   └── job_search_agent/
│       ├── agents/
│       ├── models/
│       │   ├── partial_date.py
│       │   ├── candidate_profile.py
│       │   ├── search_preferences.py
│       │   ├── search_strategy.py
│       │   ├── job_posting.py
│       │   ├── job_match.py
│       │   └── search_result.py
│       ├── orchestration/
│       │   └── agent_state.py
│       ├── services/
│       └── tools/
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.13+
- Git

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
