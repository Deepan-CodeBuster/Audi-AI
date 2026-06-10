from fastapi import FastAPI

from schemas.request import QueryRequest

from agents.sql_agent import SQLAgent

from tools.sql_validator import SQLValidator
from tools.postgres_tool import PostgresTool

app = FastAPI()

agent = SQLAgent()

@app.get("/agent-card")
def card():

    return {
        "name":"sql_agent",
        "description":"Audit SQL Agent",
        "skills":[
            "text_to_sql",
            "database_query"
        ]
    }

@app.post("/execute")
async def execute(
    request: QueryRequest
):

    sql = await agent.generate_sql(
        request.question
    )

    if not SQLValidator.validate(
        sql
    ):
        return {
            "error":
            "Unsafe SQL detected"
        }

    result = PostgresTool.execute(
        sql
    )

    return {
        "question":
            request.question,

        "sql":
            sql,

        "result":
            result
    }

