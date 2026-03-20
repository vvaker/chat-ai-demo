# 系统先跑通，不依赖真实大模型

import random
from typing import List
from app.llm.base import LLMProvider

class MockProvider(LLMProvider):
    async def generate(self, prompt:str)->str:
        return f"[MOCK] Answer for: {prompt}"
    
    async def embed(self, texts:List[str])->List[List[float]]:
        vectors = []
        for _ in texts:
            vector = [random.random() for _ in range(8)]
            vectors.append(vector)
        return vectors