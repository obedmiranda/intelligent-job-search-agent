from pathlib import Path
import asyncio
import os
from pprint import pprint

from dotenv import load_dotenv
from agent_framework.openai import OpenAIChatClient

from src.job_search_agent.agents.candidate_profile_agent import CandidateProfileAgent
from src.job_search_agent.models.candidate_profile import CandidateProfile

from .evaluators.exact_match import evaluate_list
from .evaluators.semantic_similarity import (
    create_similarity_evaluator,
    evaluate_work_experiences
)

from .evaluators.factual_consistency import (
    create_factual_consistency_evaluator,
    evaluate_factual_consistency
    
    )

DATASET_PATH = Path(__file__).resolve().parent / "datasets" / "golden"


def load_dataset():
    cases = []

    for folder in sorted(DATASET_PATH.iterdir()):
        if not folder.is_dir():
            continue

        cv_text = (folder / "input.txt").read_text(encoding="utf-8")

        expected = CandidateProfile.model_validate_json(
            (folder / "expected.json").read_text(encoding="utf-8")
        )

        cases.append({
            "case_id": folder.name,
            "input": cv_text,
            "expected": expected
        })

    return cases


async def run_evaluation():
    load_dotenv(".env")

    client = OpenAIChatClient(
        model=os.environ["OPENAI_MODEL"]
    )

    candidate_agent = CandidateProfileAgent(client)

    similarity_evaluator = create_similarity_evaluator()
    factual_consistency_evaluator = create_factual_consistency_evaluator()
    cases = load_dataset()

    for case in cases:
        print(f"[RUNNING] {case['case_id']}")

        response = await candidate_agent._agent.run(case["input"])

        actual = response.value
        case["actual"] = actual

        # Evaluate extracted skills against the ground truth
        case["skills_evaluation"] = evaluate_list(
            expected=case["expected"].skills,
            actual=actual.skills
        )

        # Evaluate semantic preservation of work experiences
        case["work_experience_evaluation"] = evaluate_work_experiences(
            expected=case["expected"].work_experience,
            actual=actual.work_experience,
            evaluator=similarity_evaluator
        )

        case["factual_consistency_evaluation"] = evaluate_factual_consistency(
            actual=case["actual"],
            cv_text=case["input"],
            evaluator=factual_consistency_evaluator
        )

        print(f"[COMPLETED] {case['case_id']}")

    return cases


if __name__ == "__main__":
    results = asyncio.run(run_evaluation())

    print(f"\nExecuted {len(results)} evaluation cases.")

    for case in results:
        print(f"\nCase: {case['case_id']}")

        print("\nSkills Evaluation:")
        pprint(case["skills_evaluation"])

        print("\nWork Experience Evaluation:")
        pprint(case["work_experience_evaluation"])

        print("\nFactual Consistency Evaluation:")
        pprint(case["factual_consistency_evaluation"])