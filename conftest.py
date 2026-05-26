import pytest
from utils.logger import logger
from utils.file_util import write_json_file

@pytest.fixture(scope="session",autouse=False)
def chat_context():
    messages = []
    logger.info("全局对话上下文初始化完成")

    yield messages

    write_json_file("chat_history.json",messages)
    logger.info("所有测试已完成,对话已保存")