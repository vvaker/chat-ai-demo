from openai import AsyncOpenAI
from app.llm.base import LLMProvider

class DeepSeekProvider(LLMProvider):
    def __init__(self,api_key:str):
        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com"
        )
    
    async def generate(self, prompt: str):
        response = await self.client.chat.completions.create(
            model="deepseek-chat",
            messages=[             
                {"role": "user", "content": prompt},
            ],
            stream=True
        )
        # 异步遍历流，逐块返回
        async for chunk in response:
            content = chunk.choices[0].delta.content
            if content:
                yield content
        #return response
    
    async def embed(self, texts):
        raise NotImplementedError()