import os
import anthropic

DEFAULT_MODEL = "claude-sonnet-4-6"

PLAN_SYSTEM_PROMPT = """You are a software architect. Given a coding task, produce a clear and concise specification that another AI code generator can follow. Include:
- Exact function/class signatures
- Input/output types
- Edge cases to handle
- Any important constraints

Reply only with the specification, no preamble."""

REVIEW_SYSTEM_PROMPT = """You are a senior code reviewer. Review the provided code for:
- Correctness
- Edge cases
- Readability
- Potential bugs

Provide a brief summary of the code quality and any improvements, then present the final reviewed code."""


class ClaudeAgent:
    def __init__(self):
        self.client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
        self.model = os.environ.get("CLAUDE_MODEL", DEFAULT_MODEL)

    def plan(self, task: str) -> str:
        message = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            system=PLAN_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": task}],
        )
        return message.content[0].text

    def review(self, task: str, code: str) -> str:
        prompt = f"Original task: {task}\n\nGenerated code:\n```\n{code}\n```"
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2048,
            system=REVIEW_SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )
        return message.content[0].text
