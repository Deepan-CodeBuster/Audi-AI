from fastapi import FastAPI

from schemas.request import QueryRequest

from agents.coordinator_agent import create_coordinator

app = FastAPI()

agent = create_coordinator()


@app.post("/ask")
async def ask(request: QueryRequest):

    result = await agent.run(
        request.question
    )

    return {
        "answer":
        result.output_structured.response,

        "steps":
        [
            step.tool.name
            for step in result.state.steps
        ]
    }