import pathlib

import autogen
from autogen import filter_config

GPT_35_MODEL_NAME = "openai_gpt35_turbo_16k"


def get_llm_config(model_name: str, config_list: list[dict] = None) -> dict:
    if config_list is None:
        config_list = autogen.config_list_from_json(
            env_or_file=str(pathlib.Path(__file__).parents[1]) + "/OAI_CONFIG_LIST"
        )

    # filter the model
    llm_config = filter_config(config_list, {"model": [model_name]})
    if not llm_config:
        raise ValueError(f"{model_name} not found in OAI_CONFIG_LIST.")
    return {
        "config_list": llm_config,
        "stream": False,
        "temperature": 0.1,
        "timeout": 60,
    }


GPT_35_LLM_CONFIG = get_llm_config(GPT_35_MODEL_NAME)
