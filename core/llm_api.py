import requests
from config.settings import BASE_URL, HEADERS, TIMEOUT, MODEL_NAME
from utils.logger import logger

class LlmApi:
    @staticmethod
    def chat(messages):
        """封装大模型对话请求"""
        payload = {
            "model": MODEL_NAME,
            "input": {"messages": messages},
            "parameters": {"result_format": "message"}
        }
        try:
            res = requests.post(
                url=BASE_URL,
                headers=HEADERS,
                json=payload,
                timeout=TIMEOUT
            )
            return res
        except Exception as e:
            logger.error(f"接口请求异常：{str(e)}")
            return None