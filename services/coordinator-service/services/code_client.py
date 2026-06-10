import requests

CODE_URL = "http://localhost:8003/execute"

def ask_code(question: str):

    response = requests.post(
        CODE_URL,
        json={
            "question": question
        }
    )

    return response.json()