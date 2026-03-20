# 业务层

from app.llm.manager import LLMManager

class ChatService:
    def __init__(self):
        self.llm = LLMManager()

    def chat(self, message:str):
        return self.llm.generate(message)
       