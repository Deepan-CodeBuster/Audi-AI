from beeai_framework.backend.chat import ChatModel
from beeai_framework.backend.message import UserMessage


class ReportAgent:

    def __init__(self):

        self.llm = ChatModel.from_name(
            "gemini:gemini-flash-lite-latest"
        )

    async def generate_report(
        self,
        user_query,
        sql_result,
        kpi_result,
        chart_result
    ):

        prompt = f"""
You are an Audit Intelligence Report Agent.

User Query:
{user_query}

SQL Results:
{sql_result}

KPI Results:
{kpi_result}

Chart Information:
{chart_result}

Create:

1. Executive Summary
2. Key Findings
3. KPI Analysis
4. Recommendations

Respond in professional audit report format.
"""

        response = await self.llm.run([
            UserMessage(prompt)
        ])

        return response.get_text_content()