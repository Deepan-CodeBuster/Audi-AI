import requests

REPORT_URL = "http://localhost:8005/execute"

def generate_report(payload):

    response = requests.post(
        REPORT_URL,
        json=payload
    )

    return response.json()