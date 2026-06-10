import requests

SQL_URL = "http://localhost:8001/execute"

def ask_sql(question: str):

    response = requests.post(
        SQL_URL,
        json={
            "question": question
        }
    )

    return response.json()