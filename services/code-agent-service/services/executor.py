import os
import re
import requests


def clean_code(code: str) -> str:
    import re

    code = re.sub(r"```python", "", code)
    code = re.sub(r"```", "", code)

    return code.strip()


SANDBOX_URL = "http://localhost:8004/execute"

def execute_code(code: str):

    response = requests.post(
        SANDBOX_URL,
        json={"code": code}
    )

    return response.json()