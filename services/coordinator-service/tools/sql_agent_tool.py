import requests

from pydantic import BaseModel

from beeai_framework.tools.tool import Tool
from beeai_framework.tools.types import StringToolOutput
from beeai_framework.emitter import Emitter


class SQLInput(BaseModel):
    question: str


class SQLAgentTool(Tool):

    name = "sql_agent"

    description = """
    Use this tool when user asks:
    counts,
    audits,
    findings,
    corrective actions,
    database questions,
    tabular information
    """

    input_schema = SQLInput

    def _create_emitter(self):

        return Emitter.root().child(
            namespace=["tool", "sql_agent"],
            creator=self
        )

    async def _run(
        self,
        input,
        options,
        context
    ):

        response = requests.post(
            "http://localhost:8001/execute",
            json={
                "question": input.question
            }
        )

        return StringToolOutput(
            str(response.json())
        )