import requests

KPI_URL = "http://localhost:8002/execute"

def ask_kpi(question: str):

    response = requests.post(
        KPI_URL,
        json={
            "question": question
        }
    )

    return response.json()