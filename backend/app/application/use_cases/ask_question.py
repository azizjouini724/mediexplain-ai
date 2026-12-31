from app.domain.interfaces.llm_provider import LLMProvider

class AskQuestion:
    def __init__(self, llm: LLMProvider):
        self.llm = llm

    def execute(self, question: str) -> str:
        return self.llm.generate(question)