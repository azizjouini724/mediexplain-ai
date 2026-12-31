from dotenv import load_dotenv
from google.genai import types
from google import genai


from app.domain.interfaces.llm_provider import LLMProvider

load_dotenv()

class GeminiProvider(LLMProvider):
        def __init__(self, system_prompt: str):
            self.system_prompt = system_prompt
            self.client = genai.Client(
            http_options=types.HttpOptions(timeout=60_000)
        )

        def generate(self, question: str) -> str:
            response = self.client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=question,
                config=types.GenerateContentConfig(
                    system_instruction=self.system_prompt,
                    thinking_config=types.ThinkingConfig(thinking_level="low")
                ),
            )
            return response.text