from dotenv import load_dotenv
from google.genai import errors,types
from google import genai
from app.domain.errors import LLMError


from app.domain.interfaces.llm_provider import LLMProvider

load_dotenv()

class GeminiProvider(LLMProvider):
        def __init__(self, system_prompt: str):
            self.system_prompt = system_prompt
            self.client = genai.Client(
            http_options=types.HttpOptions(timeout=60_000)
        )

        def generate(self, question: str) -> str:
            try:
                response = self.client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=question,
                    config=types.GenerateContentConfig(
                        system_instruction=self.system_prompt,
                        thinking_config=types.ThinkingConfig(thinking_level="low")
                    ),
                )
            except errors.APIError as e:
                if e.code == 429:  
                    raise LLMError(429, "Quota atteint, réessayez plus tard.")
                raise LLMError(503, "Service d'IA indisponible.")
            except Exception:
                raise LLMError(503, "Impossible de joindre le service d'IA.")
            return response.text