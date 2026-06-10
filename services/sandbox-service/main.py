from fastapi import FastAPI
from schemas.request import CodeRequest
from security.validator import validate_code
from executor.runner import run_code

app = FastAPI()

@app.post("/execute")
def execute(request: CodeRequest):

    validate_code(request.code)

    result = run_code(request.code)

    return result