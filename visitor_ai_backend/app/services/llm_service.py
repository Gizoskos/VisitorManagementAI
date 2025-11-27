class LLMService:
    def __init__(self, provider: str = "local"):
        self.provider = provider

    def summarize(self, text: str) -> str:
        # placeholder: call an LLM to process or summarize text
        return f"[llm summary] {text[:200]}"
