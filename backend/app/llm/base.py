# LLM抽象接口

from abc import ABC, abstractmethod
from typing import List

class LLMProvider(ABC):
    '''
    大模型服务抽象接口
    定义：所有大模型(openAI/本地模型等)必须实现的两个核心方法
    '''
    @abstractmethod
    async def generate(self,prompt: str)->str:
        """
        生成文本（对话/问答）
        :param prompt: 输入提示词
        :return: 模型返回的文本结果
        """
        pass

    @abstractmethod
    async def embed(self, texts:List[str])->List[List[float]]:
        """
        生成向量（Embedding，用于检索/知识库）
        :param texts: 文本列表
        :return: 向量列表（每个文本对应一组浮点数向量）
        """
        pass