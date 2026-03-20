import asyncio
from app.llm.manager import LLMManager

async def main():
    llm = LLMManager()
    res = await llm.generate("用一句话解释fastAPI")
    print(res)

asyncio.run(main())