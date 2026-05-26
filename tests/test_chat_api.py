# 修复模块找不到的问题（必须放在最顶部）
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

import pytest
import allure
import json
from core.llm_api import LlmApi
from utils.logger import logger
from utils.file_util import read_json_file, write_json_file

# 读取测试用例
test_cases = read_json_file("testcases/chat_case.json")
case_ids = [case["question"] for case in test_cases]


@pytest.mark.parametrize("case", test_cases, ids=case_ids)
def test_ai_chat(case,chat_context):
    messages = chat_context

    question = case["question"]
    expect = case["expect"]

    # 日志 + Allure 报告记录
    logger.info(f"▶️ 发送问题：{question}")
    allure.attach(question, name="用户问题", attachment_type=allure.attachment_type.TEXT)

    # 把用户问题加入上下文
    messages.append({"role": "user", "content": question})

    # 调用封装好的AI接口
    response = LlmApi.chat(messages)

    # 基础断言
    assert response is not None, "接口请求失败"
    assert response.status_code == 200, f"状态码异常：{response.status_code}"

    # 解析返回结果
    res_json = response.json()
    allure.attach(
        json.dumps(res_json, ensure_ascii=False, indent=2),
        name="原始响应",
        attachment_type=allure.attachment_type.JSON
    )

    # 提取AI回答
    ai_answer = res_json["output"]["choices"][0]["message"]["content"]
    logger.info(f"✅ AI回答：{ai_answer[:60]}...")

    allure.attach(
        ai_answer,
        name="AI完整回答",
        attachment_type=allure.attachment_type.TEXT
    )

    # 预期结果断言
    assert expect in ai_answer, f"预期内容不存在：{expect}"

    # 把AI回答加入上下文（多轮对话）
    messages.append({"role": "assistant", "content": ai_answer})
