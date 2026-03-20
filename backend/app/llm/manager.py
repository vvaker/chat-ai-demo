from app.llm.deepseek_provider import DeepSeekProvider

class LLMManager:
    def __init__(self):
        api_key = "xxxxxxxxxxxxxx"
        self.provider = DeepSeekProvider(api_key)

    def generate(self,prompt:str):
        return self.provider.generate(prompt)
    
    def embed(self, texts):
        return self.provider.embed(texts)