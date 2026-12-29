from azure.ai.evaluation import SimilarityEvaluator

from src.job_search_agent.models.candidate_profile import WorkExperience

from evals.model_config import get_model_config


def create_similarity_evaluator() -> SimilarityEvaluator:
    
    return SimilarityEvaluator(
        model_config=get_model_config(), 
        threshold=3)
 

def match_work_experiences(expected:list[WorkExperience], actual:list[WorkExperience])-> list[tuple[WorkExperience,WorkExperience]]:
    matches = []
    remaining = actual.copy()

    for expected_experience in expected:
        for index, actual_experience in enumerate(remaining):

            if (
                expected_experience.company == actual_experience.company
                and expected_experience.job_title == actual_experience.job_title
            ):
                matches.append(
                    (expected_experience, actual_experience)
                )
                remaining.pop(index)
                break

    return matches


def evaluate_work_experiences(expected: list[WorkExperience],actual: list[WorkExperience],evaluator: SimilarityEvaluator) -> list[dict]:

    matches = match_work_experiences(expected, actual)
    results = []

    for expected_experience, actual_experience in matches:

        result = {
            "company": expected_experience.company,
            "job_title": expected_experience.job_title
        }

        for field in ("responsibilities", "achievements"):

            expected_values = getattr(expected_experience, field)
            actual_values = getattr(actual_experience, field)

            if not expected_values or not actual_values:
                result[field] = None
                continue

            evaluation = evaluator(
                query=f"Extract the professional {field} from the resume.",
                response="\n".join(actual_values),
                ground_truth="\n".join(expected_values)
            )

            result[field] = {
                "score": evaluation["similarity_score"],
                "passed": evaluation["similarity_passed"],
                "reason": evaluation["similarity_reason"]
            }

        results.append(result)

    return results