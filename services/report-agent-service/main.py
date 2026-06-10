from fastapi import FastAPI

from schemas.request import ReportRequest
from agents.report_agent import ReportAgent

app = FastAPI()

agent = ReportAgent()

@app.get("/agent-card")
def card():

    import json

    with open(
        "cards/report_agent_card.json"
    ) as f:

        return json.load(f)
    
@app.post("/execute")
async def execute(
    request: ReportRequest
):

    report = await agent.generate_report(
        request.user_query,
        request.sql_result,
        request.kpi_result,
        request.chart_result
    )

    return {
        "report": report
    }