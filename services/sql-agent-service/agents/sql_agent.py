from beeai_framework.agents.requirement.agent import RequirementAgent
from beeai_framework.backend.chat import ChatModel

from beeai_framework.backend.message import UserMessage

from prompts.sql_prompt import SQL_SYSTEM_PROMPT

from tools.schema_tool import SchemaTool


class SQLAgent:

    def __init__(self):

        self.llm = ChatModel.from_name(
            "gemini:gemini-flash-lite-latest"
        )

    async def generate_sql(
        self,
        question
    ):

        schema = SchemaTool.get_schema()

        prompt = SQL_SYSTEM_PROMPT.format(
            schema=schema
        )

        response = await self.llm.run([
            UserMessage(
                f"""
                {prompt}

                Question:
                {question}
                """
            )
        ])

        sql = response.get_text_content()

        return sql.strip()