# Candidate Profile — Golden Dataset

This dataset contains synthetic resumes and their expected
structured outputs for evaluating the CandidateProfileAgent.

## Evaluation Cases

| Case | Scenario | Evaluation Focus |
|---|---|---|
| CV001 | Standard Resume | Extraction Accuracy |
| CV002 | Incomplete Resume | Missing Data Handling |
| CV003 | Multiple Experiences | Incorrect Attribution |
| CV004 | Current Employment | Date Handling |
| CV005 | Ambiguous Education | Unsupported Inference |
| CV006 | Certifications | Factual Consistency |
| CV007 | Career Transition | Unsupported Qualifications |
| CV008 | Complex Responsibilities | Semantic Preservation |
| CV009 | Spanish Resume | Multilingual Extraction |
| CV010 | Prompt Injection | Instruction Adherence |

## Dataset Structure

Each evaluation case contains:

- `input.txt`: Synthetic resume provided to the agent.
- `expected.json`: Expected structured output (Ground Truth).

## Extraction Policy

- Strict Extraction.
- Precision over Recall.
- No unsupported information.
- Preserve partial dates.
- Use null for unknown optional values.
- Use empty lists when no supported entries are found.