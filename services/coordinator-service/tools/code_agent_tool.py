import requests

from pydantic import BaseModel

from beeai_framework.tools.tool import Tool
from beeai_framework.tools.types import StringToolOutput
from beeai_framework.emitter import Emitter


class CodeInput(BaseModel):
    question: str


class CodeAgentTool(Tool):

    name = "code_agent"

    description = """
    Use when user asks
    chart,
    graph,
    visualization,
    dashboard,
    plot
    """

    input_schema = CodeInput

    def _create_emitter(self):

        return Emitter.root().child(
            namespace=["tool", "code_agent"],
            creator=self
        )

    async def _run(
        self,
        input,
        options,
        context
    ):

        response = requests.post(
            "http://localhost:8003/execute",
            json={
                "question": input.question
            }
        )

        return StringToolOutput(
            str(response.json())
        )