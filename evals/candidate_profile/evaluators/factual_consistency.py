from evals.model_config import get_model_config
from azure.ai.evaluation import GroundednessEvaluator
from src.job_search_agent.models.candidate_profile import CandidateProfile

def create_factual_consistency_evaluator()->GroundednessEvaluator:

  return GroundednessEvaluator(
    model_config=get_model_config(), 
    threshold=3)
  
def evaluate_factual_consistency(actual:CandidateProfile, cv_text: str, evaluator: GroundednessEvaluator)->dict:
    actual_to_text = actual.model_dump_json(exclude_none=True)

    evaluation = evaluator(
       response = actual_to_text,
       context = cv_text
    )

    return {
    "score": evaluation["groundedness_score"],
    "passed": evaluation["groundedness_passed"],
    "reason": evaluation["groundedness_reason"]
}
  




