import os 

from azure.ai.evaluation import OpenAIModelConfiguration

def get_model_config() -> OpenAIModelConfiguration:
    return OpenAIModelConfiguration(
        type="openai",
        api_key=os.environ["OPENAI_API_KEY"],
        model=os.environ["OPENAI_MODEL"],
        base_url="https://api.openai.com/v1"
    )

