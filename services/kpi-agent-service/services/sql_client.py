import requests

class SQLClient:

    BASE_URL = "http://localhost:8001"

    @staticmethod
    def ask(question):

        response = requests.post(
            f"{SQLClient.BASE_URL}/execute",
            json={
                "question": question
            }
        )

        response.raise_for_status()

        return response.json()