from dataclasses import dataclass
from .claude_agent import ClaudeAgent
from .codex_client import CodexClient


@dataclass
class PipelineResult:
    task: str
    spec: str
    raw_code: str
    review: str


class Pipeline:
    def __init__(self):
        self.claude = ClaudeAgent()
        self.codex = CodexClient()

    def run(self, task: str) -> PipelineResult:
        spec = self.claude.plan(task)
        raw_code = self.codex.generate(spec)
        review = self.claude.review(task, raw_code)
        return PipelineResult(task=task, spec=spec, raw_code=raw_code, review=review)
