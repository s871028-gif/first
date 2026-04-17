import os
from openai import OpenAI

DEFAULT_MODEL = "codex-mini-latest"

SYSTEM_PROMPT = """You are an expert programmer. Generate clean, correct, and well-structured code based on the given specification. Output only the code with no explanation or markdown fences."""


class CodexClient:
    def __init__(self):
        self.client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
        self.model = os.environ.get("CODEX_MODEL", DEFAULT_MODEL)

    def generate(self, spec: str) -> str:
        response = self.client.responses.create(
            model=self.model,
            instructions=SYSTEM_PROMPT,
            input=spec,
        )
        return response.output_text
