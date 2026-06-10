from beeai_framework.backend.chat import ChatModel
from beeai_framework.backend.message import UserMessage

class CodeAgent:

    def __init__(self):

        self.llm = ChatModel.from_name(
            "gemini:gemini-flash-lite-latest"
        )

    async def generate_code(self, task, data):

        prompt = f"""
You are a Python Data Analyst.

Task:
{task}

Data:
{data}

Rules:
- Use pandas
- Use matplotlib
- Always output a chart if visualization is needed
- Save output as output.png if chart is created
- Return ONLY python code
"""

        response = await self.llm.run([
            UserMessage(prompt)
        ])

        return response.get_text_content()