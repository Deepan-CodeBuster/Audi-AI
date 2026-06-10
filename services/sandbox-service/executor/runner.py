import os
import re
import uuid

def clean_code(code: str):

    code = re.sub(r"```python", "", code)
    code = re.sub(r"```", "", code)

    code = re.sub(r"```", "", code)

    return code.strip()


def run_code(code: str):
    
    code = clean_code(code)

    output_dir = "storage/output"
    os.makedirs(output_dir, exist_ok=True)

    file_id = str(uuid.uuid4())
    file_path = os.path.join(output_dir, f"{file_id}.py")

    with open(file_path, "w") as f:
        f.write(code)

    local_vars = {}

    exec(code, {}, local_vars)

    files = os.listdir(output_dir)

    return {
        "status": "executed",
        "file_id": file_id,
        "outputs": files
    }