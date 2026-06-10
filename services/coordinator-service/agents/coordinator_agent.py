from beeai_framework.agents.requirement.agent import RequirementAgent
from beeai_framework.backend.chat import ChatModel

from tools.sql_agent_tool import SQLAgentTool
from tools.kpi_agent_tool import KPIAgentTool
from tools.code_agent_tool import CodeAgentTool
from tools.report_agent_tool import ReportAgentTool


def create_coordinator():

    llm = ChatModel.from_name(
        "gemini:gemini-flash-lite-latest"
    )

    return RequirementAgent(
        llm=llm,
        name="Audit Coordinator",
        instructions="""
        You are an Audit Intelligence Coordinator.

        Decide which tools should answer.

        SQL Agent:
        database questions

        KPI Agent:
        statistics and metrics

        Code Agent:
        charts and visualizations

        Report Agent:
        Summaries Executive reports and Audit insights

        Use only one tool.
        """,
        tools=[
            SQLAgentTool(),
            KPIAgentTool(),
            CodeAgentTool(),
            ReportAgentTool()
        ]
    )