API_KEY = "sk-75b5b0006d73437092bc0f071b5c82bf"
BASE_URL = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
MODEL_NAME = "qwen-plus"
TIMEOUT = 60

HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}"
}