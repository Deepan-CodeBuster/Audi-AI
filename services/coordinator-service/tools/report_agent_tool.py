import requests

from pydantic import BaseModel

from beeai_framework.tools.tool import Tool
from beeai_framework.tools.types import StringToolOutput
from beeai_framework.emitter import Emitter


class ReportInput(BaseModel):
    user_query: str
    agent_result: str


class ReportAgentTool(Tool):

    name = "report_agent"

    description = """
    Create final business summary.
    """

    input_schema = ReportInput

    def _create_emitter(self):

        return Emitter.root().child(
            namespace=["tool", "report_agent"],
            creator=self
        )

    async def _run(
        self,
        input,
        options,
        context
    ):

        response = requests.post(
            "http://localhost:8005/execute",
            json={
                "user_query": input.user_query,
                "agent_result": input.agent_result
            }
        )

        return StringToolOutput(
            str(response.json())
        )