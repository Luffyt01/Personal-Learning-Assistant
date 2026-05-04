from click import prompt
from openai import AsyncOpenAI
from app.config.settings import OPENAI_API_KEY, DEFAULT_MODEL, TEMPERATURE, OPENAI_BASE_URL

class OpenAIClient:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)

    async def generate_response(self, prompt: str) -> str:
        # Simple Response Generation
        try:
            response = await self.client.chat.completions.create(
                model=DEFAULT_MODEL,
                messages=[{"role": "user", "content": prompt}],
            )
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")


    async def explain_concept(self, topic: str, complexity: str = "beginner") -> str:
        # Generate concept explanation
        prompt = f"""
        Explain the concept of "{topic}" for a {complexity} level learner.
        Make it clear, concise, and easy to understand.
        Include key points and examples where helpful.
        """
        return await self.generate_response(prompt)