import requests

from pydantic import BaseModel

from beeai_framework.tools.tool import Tool
from beeai_framework.tools.types import StringToolOutput
from beeai_framework.emitter import Emitter


class KPIInput(BaseModel):
    question: str


class KPIAgentTool(Tool):

    name = "kpi_agent"

    description = """
    Use for KPI calculations.
    averages,
    highest,
    lowest,
    trends,
    metrics,
    statistics
    """

    input_schema = KPIInput

    def _create_emitter(self):

        return Emitter.root().child(
            namespace=["tool", "kpi_agent"],
            creator=self
        )

    async def _run(
        self,
        input,
        options,
        context
    ):

        response = requests.post(
            "http://localhost:8002/execute",
            json={
                "question": input.question
            }
        )

        return StringToolOutput(
            str(response.json())
        )