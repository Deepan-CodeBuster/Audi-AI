from fastapi import FastAPI

from schemas.request import QueryRequest
from agents.kpi_agent import KPIAgent

app = FastAPI()

agent = KPIAgent()

@app.get("/agent-card")
def card():

    import json

    with open(
        "cards/kpi_agent_card.json"
    ) as f:

        return json.load(f)
    
@app.post("/execute")
async def execute(
    request: QueryRequest
):

    return await agent.run(
        request.question
    )