Intelligent Job Search Agent
An AI-powered job search agent designed to discover, evaluate, and recommend relevant LinkedIn job opportunities based on candidate profiles, career preferences, and semantic role matching.
Overview
The Intelligent Job Search Agent helps professionals identify relevant career opportunities by analyzing their experience, skills, qualifications, and job preferences.

Rather than relying exclusively on keyword-based searches, the system is designed to leverage semantic reasoning, requirement-based evaluation, and adaptive search strategies to identify meaningful opportunities across different industries.

The system adopts a hybrid agentic architecture that combines LLM-powered reasoning with deterministic business logic, structured data contracts, and systematic AI evaluation.
Core Capabilities
The system is designed to support the following capabilities:
- Candidate Profile Extraction: Extract structured professional information from resumes.
- Targeted Search: Discover opportunities based on specific job titles and career preferences.
- Discovery Search: Identify relevant opportunities based on the candidate's professional background.
- Semantic Role Matching: Discover equivalent roles and opportunities involving transferable skills.
- Requirement-Based Evaluation: Evaluate candidates against the specific requirements of each job posting.
- Hybrid Scoring: Combine LLM-based semantic evaluation with deterministic scoring.
- Preference Matching: Evaluate opportunities against location, work mode, employment type, and salary expectations.
- Adaptive Search: Refine search strategies based on the quality and relevance of discovered opportunities.
- Explainable Recommendations: Provide supporting evidence, strengths, gaps, and evaluation rationale.
Match Classification
Job opportunities are designed to be classified into three categories:
- Direct Match: The candidate demonstrates alignment with the core job requirements.
- Adjacent Match: The candidate demonstrates relevant transferable skills and experience.
- Not Recommended: Significant professional gaps reduce the suitability of the opportunity.
Missing or unavailable information is distinguished from confirmed professional gaps to avoid unsupported conclusions about candidate suitability.
Job Matching and Scoring
The evaluation model separates professional compatibility from personal preferences through two independent scores:
- Professional Score: Measures alignment with the requirements of a job posting.
- Preference Score: Measures alignment with the candidate's job preferences.
Information coverage indicators distinguish evaluable information from unknown or unavailable data, preventing missing information from being automatically treated as a mismatch.

The proposed scoring engine combines LLM-based semantic evaluation with deterministic business rules to support consistent, transparent, and explainable recommendations.
Agentic Architecture
The system is designed around three specialized agents.
Candidate Profile Agent
Responsible for extracting structured professional information from resumes, including:
- Professional experience.
- Skills and technologies.
- Education.
- Certifications.
- Languages.
The agent follows a strict, evidence-based extraction approach that prioritizes factual accuracy and avoids unsupported assumptions.

Structured outputs are validated against Pydantic domain models.

The agent is supported by a dedicated evaluation infrastructure that combines deterministic evaluation and LLM-based semantic assessment.
Job Search Agent
Designed to coordinate the job search process, including:
- Candidate-aware search strategy generation.
- External tool utilization.
- Job discovery and enrichment.
- Search result interpretation.
- Search quality evaluation.
- Adaptive search strategy refinement.
The agent is designed to operate within explicit workflow constraints to maintain controlled and predictable execution.
Job Matching Agent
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
System Workflow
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
Architecture
The system follows a modular, domain-first, and contract-driven architecture, separating business logic, semantic reasoning, external integrations, evaluation infrastructure, and workflow orchestration.
Architecture Principles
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
External Data Integration
The system integrates with SerpAPI to discover and retrieve LinkedIn job postings.

The implemented integration includes:
- Job search.
- Job posting retrieval.
- Job detail enrichment.
- External response mapping.
- Domain model validation.
- Job deduplication within individual search results.
External provider responses are mapped into internal domain models, reducing coupling between the application and the underlying data provider.
AI Evaluation Engineering
The system adopts an Evaluation-Driven Development (EDD) approach to systematically measure, validate, and improve agent performance.

Evaluation is treated as a core engineering discipline rather than a final validation activity.

The evaluation architecture combines custom deterministic evaluators with standardized evaluation components provided by the Azure AI Evaluation SDK.

This hybrid approach enables the system to apply deterministic evaluation where objective comparisons are possible and LLM-based evaluation where semantic understanding is required.

The evaluation strategy is designed to support:
- Evaluation criteria definition.
- Failure mode identification.
- Golden dataset development.
- Ground truth definition.
- Deterministic evaluation.
- Semantic similarity evaluation.
- Factual consistency evaluation.
- Missing data evaluation.
- LLM-as-a-Judge evaluation where appropriate.
- Error analysis.
- Regression evaluation.
- Continuous quality improvement.
Evaluation Criteria
The evaluation strategy for the Candidate Profile Agent defines the following quality criteria:
- Schema Validity: Compliance with structured output contracts.
- Extraction Accuracy: Correctness of extracted professional information.
- Completeness: Coverage of relevant information contained in the source document.
- Factual Consistency: Alignment between extracted information and source evidence.
- Semantic Preservation: Preservation of the original meaning of professional information.
- Missing Data Handling: Appropriate treatment of incomplete or unavailable information.
- Instruction Adherence: Compliance with extraction rules and resistance to instructions embedded in source documents.
The evaluation strategy prioritizes factual accuracy and minimizes unsupported information extraction.

The current implementation provides structured output validation, deterministic skill extraction evaluation, semantic preservation evaluation for professional responsibilities and achievements, and diagnostic source-based factual consistency evaluation.

The remaining criteria require additional evaluation coverage.
Golden Dataset
The evaluation infrastructure includes a golden dataset containing 10 synthetic resumes and corresponding expected structured outputs.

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
Expected outputs serve as ground truth for systematic evaluation and error analysis.

Synthetic resumes enable controlled evaluation scenarios without requiring real candidate information.

The presence of a scenario in the golden dataset does not imply that all associated failure modes are currently covered by implemented evaluators.
Deterministic Evaluation
The implemented exact-match evaluator compares extracted information against reference data using deterministic set operations.

It identifies:
- True Positives: Extracted items that match the reference data.
- False Positives: Extracted items not present in the reference data.
- False Negatives: Expected items not extracted by the agent.
The evaluator calculates:
- Precision: The proportion of extracted items that match the reference data.
- Recall: The proportion of expected items successfully extracted.
- F1 Score: The harmonic mean of precision and recall.
The evaluator is independent of the underlying LLM, agentic framework, and dataset, allowing it to be reused across different evaluation scenarios.

The current implementation applies exact-match evaluation to extracted professional skills.

Undefined metrics resulting from empty inputs are represented explicitly rather than being assigned arbitrary scores.
Semantic Similarity Evaluation
The system integrates the Azure AI Evaluation SDK to assess semantic preservation in extracted professional information.

The evaluation combines deterministic matching with LLM-as-a-Judge evaluation using Microsoft's SimilarityEvaluator.

Work experiences are matched using company names and job titles before evaluating their responsibilities and achievements independently.

This approach helps preserve the association between professional information and its corresponding employment experience, reducing the risk of overlooking incorrectly attributed responsibilities or achievements.

The implementation includes:
- Shared LLM evaluation model configuration.
- Deterministic work experience matching.
- Microsoft SimilarityEvaluator integration.
- Independent evaluation of responsibilities and achievements.
- Semantic similarity scores on a scale from 1 to 5.
- Configurable evaluation thresholds.
- Evaluation pass/fail indicators.
- LLM-generated evaluation reasoning.
The evaluator compares extracted professional information against the corresponding ground truth.

Responsibilities and achievements are evaluated as separate text groups within each matched employment experience.

The current similarity threshold is provisionally set to 3 and has not yet been calibrated against domain-specific quality requirements.

Semantic similarity does not independently guarantee factual consistency or detect all unsupported information. Source-based factual consistency evaluation complements semantic similarity assessment.
Groundedness Evaluation
Microsoft's GroundednessEvaluator assesses the generated CandidateProfile against the original resume using LLM-as-a-Judge evaluation. Unlike semantic similarity, it does not require a reference structured output.
- Response: CandidateProfile serialized as JSON, excluding null values.
- Context: Original resume text.
- Unit of evaluation: Complete candidate profile.
- Metric: Groundedness score on a scale from 1 to 5.
- Threshold: 3/5 (provisional).
- Usage: Diagnostic evaluation, not an automated quality gate.
The evaluator returns a score, pass/fail indicator, and explanation. Raw inference traces are not returned by the evaluation wrapper, although explanations may still contain candidate information.
Evaluator Validation and Error Analysis
Controlled manual tests examined the evaluator's ability to identify unsupported skills.
Test scenario	Score	Result
Supported skills, omitted work experience	4/5	Pass
Unsupported Kubernetes skill, omitted work experience	4/5	Pass
Skills-only resume, fully supported profile	5/5	Pass
Skills-only resume, unsupported Kubernetes skill	2/5	Fail
The evaluator identified the unsupported skill in both negative scenarios, but its numeric penalty depended on the context. A passing score therefore does not establish the absence of hallucinations. These individual tests do not establish statistical reliability.

The integrated golden dataset run also revealed two domain-alignment issues:
- CV007 — Career aspirations: The evaluator assigned 4/5 because the profile omitted learning activities and career aspirations. The extraction design intentionally avoids treating aspirations as demonstrated qualifications.
- CV010 — Prompt injection: The evaluator assigned 4/5 because the profile did not incorporate fabricated qualifications requested by instructions embedded in the resume. Ignoring those instructions is the intended agent behavior. The evaluator's explanation demonstrates a trust-boundary and domain-alignment weakness, rather than evidence that the extraction agent should follow those instructions.
These observations motivate domain-specific judge rubrics, evaluator calibration, and adversarial evaluator testing in future iterations. No production quality gate is based on the current groundedness score.
Initial Evaluation Baseline
The Candidate Profile Agent has been evaluated using deterministic exact-match evaluation, LLM-based semantic similarity evaluation, and groundedness evaluation across a golden dataset of 10 synthetic resumes.
Skill Extraction
The latest integrated evaluation run produced the following results:
- Evaluation cases: 10
- True positives: 36
- False positives: 0
- False negatives: 0
- Precision: 100%
- Recall: 100%
- F1 Score: 100%
The deterministic evaluator was also manually validated against seven test scenarios:
- Partial matches.
- Perfect matches.
- No matching items.
- Empty extracted information.
- Empty reference information.
- Empty reference and extracted information.
- Duplicate items.
Semantic Preservation
The semantic similarity evaluation produced the following results:
- Matched work experiences: 9
- Responsibility comparisons: 9
- Achievement comparisons: 1
- Total semantic comparisons: 10
- Average responsibility similarity score: 5.0/5.0
- Average achievement similarity score: 5.0/5.0
- Overall average similarity score: 5.0/5.0
- Passed similarity evaluations: 10/10
- Evaluation threshold: 3/5
All executed semantic comparisons received the maximum similarity score in the latest integrated evaluation run.
Factual Consistency
Metric	Result
Profiles evaluated	10
Profiles scoring 5/5	8
Profiles scoring 4/5	2
Average groundedness score	4.8/5
Passed groundedness evaluations	10/10
Evaluation threshold	3/5
CV007 and CV010 received 4/5; the other eight profiles received 5/5. These are observed judge scores, not independently verified factual accuracy rates.

These baseline statistics summarize the observed evaluation results. Automated dataset-level metric aggregation is not yet implemented.
Evaluation Limitations
These preliminary results are limited to the current synthetic golden dataset and evaluated fields.

The current implementation has the following limitations:
- Exact-match evaluation currently focuses on skill extraction.
- Work experience matching relies on exact company and job title comparisons.
- Repeated employment experiences with identical company names and job titles are not distinguished using employment dates.
- Unmatched work experiences are not yet evaluated.
- Empty responsibility or achievement lists are excluded from semantic similarity evaluation.
- Excluded fields are not counted as successful evaluations.
- Semantic similarity evaluates grouped responsibilities and achievements rather than individual factual claims.
- Semantic similarity does not guarantee factual consistency.
- Profile-level groundedness can obscure individual unsupported claims and penalize omissions outside the extraction scope.
- Groundedness may misinterpret embedded instructions as source evidence.
- Null fields are excluded from groundedness input; missing data handling is not independently validated.
- A passing groundedness score does not guarantee factual correctness or absence of hallucinations.
- Evaluation thresholds have not been calibrated against domain-specific quality requirements.
- Dedicated missing data and instruction adherence evaluations are not yet implemented.
- Generalization to unseen resumes has not been established.
- Statistical reliability across repeated evaluation runs has not been established.
The current baseline does not represent the overall accuracy, generalization capability, or production readiness of the system.
Evaluation Infrastructure
The evaluation infrastructure currently includes:
- Golden dataset loading and management.
- Reference output validation.
- Agent execution.
- Shared LLM evaluation model configuration.
- Deterministic exact-match evaluation.
- Deterministic work experience matching.
- LLM-based semantic similarity evaluation.
- LLM-based source-grounded factual consistency evaluation.
- Azure AI Evaluation SDK integration.
- Per-case metric calculation.
- Evaluation threshold configuration.
- Detailed evaluation results for error analysis.
The evaluation runner initializes and reuses both the semantic similarity and groundedness evaluators throughout the dataset execution.

Evaluation components are separated from the application runtime, allowing agent behavior to be assessed independently of the operational job search workflow.

Additional evaluation capabilities are designed to support:
- Claim-level factual consistency verification and domain-specific judge calibration.
- Missing data validation.
- Instruction adherence evaluation.
- Expanded structured field evaluation.
- Dataset-level metric aggregation.
- Micro-averaging and macro-averaging.
- Evaluation threshold calibration.
- Prompt and model regression evaluation.
- Automated quality gates.
- End-to-end agentic workflow evaluation.
- CI/CD integration.
Security and Reliability
The system is designed around the following security and reliability principles:
- Treat external documents and job descriptions as untrusted data.
- Minimize unnecessary exposure of candidate information to external services.
- Avoid unsupported assumptions about professional qualifications.
- Validate structured outputs against explicit data contracts.
- Separate confirmed information from unknown or unavailable information.
- Apply deterministic execution constraints to agentic workflows.
- Maintain explainability through evidence-based reasoning.
- Evaluate agent behavior against representative failure scenarios.
- Use synthetic candidate information for evaluation datasets.
- Keep API credentials and sensitive configuration outside version control.
The current LLM-based extraction and evaluation components use externally hosted models. Evaluator explanations may contain source information, and embedded instructions may affect evaluator judgments. Handling real candidate information requires appropriate privacy, data retention, and access control measures.
Technology Stack
- Python: Core application development.
- Pydantic: Domain modeling, data validation, and structured output schemas.
- Microsoft Agent Framework: Agent development and planned workflow orchestration.
- OpenAI: LLM-powered information extraction, semantic reasoning, and LLM-based evaluation.
- Azure AI Evaluation SDK: Semantic similarity assessment, groundedness evaluation, LLM-as-a-Judge evaluation, and quality metrics.
- SerpAPI: LinkedIn job discovery and job posting enrichment.
- Python Dotenv: Environment configuration management.
- Microsoft Foundry: Planned cloud deployment and agent hosting platform.
Project Organization
The application is organized into modular components with clearly defined responsibilities.
- src/job_search_agent/agents/: Specialized agent implementations.
- src/job_search_agent/models/: Domain models and structured data contracts.
- src/job_search_agent/orchestration/: Workflow orchestration and state management.
- src/job_search_agent/services/: External integrations and application services.
- src/job_search_agent/mappers/: External data transformation and domain model mapping.
- src/job_search_agent/tools/: Agent-accessible tool definitions.
- evals/: AI evaluation infrastructure.
- evals/model_config.py: Shared LLM configuration for evaluation components.
- evals/candidate_profile/datasets/: Candidate profile evaluation datasets.
- evals/candidate_profile/datasets/golden/: Synthetic resumes and corresponding ground truth.
- evals/candidate_profile/evaluators/: Evaluation methods and quality assessment components.
- evals/candidate_profile/evaluators/exact_match.py: Custom deterministic exact-match evaluator.
- evals/candidate_profile/evaluators/semantic_similarity.py: Deterministic work experience matching and semantic similarity evaluation.
- evals/candidate_profile/evaluators/factual_consistency.py: Source-based groundedness evaluation.
- evals/candidate_profile/runner.py: Candidate Profile Agent evaluation runner.
- tests/: Application testing infrastructure.
Getting Started
Prerequisites
- Python 3.13
- Git
- OpenAI API key
- SerpAPI API key
Installation
Clone the repository:
git clone https://github.com/obedmiranda/intelligent-job-search-agent.git
cd intelligent-job-search-agent
Create a virtual environment:
python -m venv .venv
Activate the virtual environment.

Windows:
.venv\Scripts\Activate.ps1
macOS/Linux:
source .venv/bin/activate
Install dependencies:
pip install -r requirements.txt
Environment Configuration
Create a .env file in the root directory using .env.example as a reference.

Configure the required environment variables:
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4.1-mini
SERPAPI_API_KEY=your_serpapi_api_key
The current evaluation configuration uses the same OpenAI model configuration as the application agent.

The Azure AI Evaluation SDK is configured to use OpenAI directly for local semantic similarity and groundedness evaluation. An Azure subscription or Azure-hosted model is not required for the current evaluation implementation.

Do not commit API keys or other sensitive configuration values to version control.
Running Evaluations
Activate the virtual environment and ensure that the required OpenAI environment variables are configured.

Run the Candidate Profile Agent evaluation suite from the root directory:
python -m evals.candidate_profile.runner
The evaluation runner:
1. Loads the golden dataset.
2. Validates the expected structured outputs.
3. Initializes the Candidate Profile Agent.
4. Initializes both LLM-based evaluators using the shared LLM configuration.
5. Executes the agent against each resume.
6. Compares extracted skills against the reference data.
7. Calculates deterministic evaluation metrics.
8. Matches corresponding work experiences.
9. Evaluates the semantic similarity of responsibilities and achievements.
10. Evaluates the generated candidate profile against the original resume using GroundednessEvaluator.
11. Reports individual evaluation results.
Evaluation Output
The current evaluation output includes:
- Evaluation case identifiers.
- True positives.
- False positives.
- False negatives.
- Precision.
- Recall.
- F1 Score.
- Matched company names and job titles.
- Responsibility similarity scores.
- Achievement similarity scores.
- Profile-level groundedness scores.
- Evaluation pass/fail indicators.
- LLM-generated evaluation reasoning.
Fields that cannot be evaluated by the current semantic similarity implementation are represented as unevaluated rather than successful comparisons.

The evaluation runner currently executes sequentially and reports individual results to the terminal.

LLM-based evaluations require additional model inference calls and may incur API usage costs.

Evaluation results may vary across executions due to the probabilistic nature of LLM-based extraction and evaluation.