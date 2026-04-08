"""Proxy models."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from Didata.model.proxy.llms.aimlapi import AimlapiLLMClient
    from Didata.model.proxy.llms.burncloud import BurnCloudLLMClient
    from Didata.model.proxy.llms.chatgpt import OpenAILLMClient
    from Didata.model.proxy.llms.claude import ClaudeLLMClient
    from Didata.model.proxy.llms.deepseek import DeepseekLLMClient
    from Didata.model.proxy.llms.gemini import GeminiLLMClient
    from Didata.model.proxy.llms.gitee import GiteeLLMClient
    from Didata.model.proxy.llms.infiniai import InfiniAILLMClient
    from Didata.model.proxy.llms.minimax import MiniMaxLLMClient
    from Didata.model.proxy.llms.moonshot import MoonshotLLMClient
    from Didata.model.proxy.llms.ollama import OllamaLLMClient
    from Didata.model.proxy.llms.siliconflow import SiliconFlowLLMClient
    from Didata.model.proxy.llms.spark import SparkLLMClient
    from Didata.model.proxy.llms.tongyi import TongyiLLMClient
    from Didata.model.proxy.llms.wenxin import WenxinLLMClient
    from Didata.model.proxy.llms.yi import YiLLMClient
    from Didata.model.proxy.llms.zhipu import ZhipuLLMClient


def __lazy_import(name):
    module_path = {
        "OpenAILLMClient": "Didata.model.proxy.llms.chatgpt",
        "BurnCloudLLMClient": "Didata.model.proxy.llms.burncloud",
        "ClaudeLLMClient": "Didata.model.proxy.llms.claude",
        "GeminiLLMClient": "Didata.model.proxy.llms.gemini",
        "AimlapiLLMClient": "Didata.model.proxy.llms.aimlapi",
        "SiliconFlowLLMClient": "Didata.model.proxy.llms.siliconflow",
        "SparkLLMClient": "Didata.model.proxy.llms.spark",
        "TongyiLLMClient": "Didata.model.proxy.llms.tongyi",
        "WenxinLLMClient": "Didata.model.proxy.llms.wenxin",
        "ZhipuLLMClient": "Didata.model.proxy.llms.zhipu",
        "YiLLMClient": "Didata.model.proxy.llms.yi",
        "MoonshotLLMClient": "Didata.model.proxy.llms.moonshot",
        "OllamaLLMClient": "Didata.model.proxy.llms.ollama",
        "DeepseekLLMClient": "Didata.model.proxy.llms.deepseek",
        "GiteeLLMClient": "Didata.model.proxy.llms.gitee",
        "InfiniAILLMClient": "Didata.model.proxy.llms.infiniai",
        "MiniMaxLLMClient": "Didata.model.proxy.llms.minimax",
    }

    if name in module_path:
        module = __import__(module_path[name], fromlist=[name])
        return getattr(module, name)
    else:
        raise AttributeError(f"module {__name__} has no attribute {name}")


def __getattr__(name):
    return __lazy_import(name)


__all__ = [
    "OpenAILLMClient",
    "BurnCloudLLMClient",
    "ClaudeLLMClient",
    "GeminiLLMClient",
    "TongyiLLMClient",
    "ZhipuLLMClient",
    "WenxinLLMClient",
    "AimlapiLLMClient",
    "SiliconFlowLLMClient",
    "SparkLLMClient",
    "YiLLMClient",
    "MoonshotLLMClient",
    "OllamaLLMClient",
    "DeepseekLLMClient",
    "GiteeLLMClient",
    "InfiniAILLMClient",
    "MiniMaxLLMClient",
]
