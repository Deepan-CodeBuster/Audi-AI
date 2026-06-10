from fastapi import FastAPI
from schemas.request import QueryRequest
from agents.code_agent import CodeAgent
from services.executor import execute_code

import os

app = FastAPI()

agent = CodeAgent()

os.makedirs("output", exist_ok=True)

@app.get("/agent-card")
def card():

    return {
        "name": "code_agent",
        "description": "Python execution and visualization agent",
        "skills": [
            "chart_generation",
            "data_analysis",
            "code_execution"
        ]
    }

@app.post("/execute")
async def execute(request: QueryRequest):

    code = await agent.generate_code(
        request.task,
        request.data
    )

    result = execute_code(code)

    return {
        "code": code,
        "result": result
    }

