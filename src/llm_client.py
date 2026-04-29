import os


class LLMClient:
    """Small wrapper around OpenAI Responses API."""

    def __init__(self, model: str = "gpt-4.1-mini"):
        self.model = model
        self.api_key = os.getenv("OPENAI_API_KEY")

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        if not self.api_key:
            raise RuntimeError(
                "LLM mode requires OPENAI_API_KEY. "
                "Set it in your environment before running."
            )

        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError(
                "LLM mode requires the openai package. "
                "Install dependencies with: pip install -r requirements.txt"
            ) from exc

        client = OpenAI(api_key=self.api_key)
        response = client.responses.create(
            model=self.model,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response.output_text.strip()
