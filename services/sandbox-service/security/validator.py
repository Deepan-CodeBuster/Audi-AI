BLACKLIST = [
    "sys",
    "subprocess",
    "socket",
    "shutil",
    "pathlib",
    "eval",
    "exec",
    "__import__"
]

def validate_code(code: str):

    for word in BLACKLIST:
        if word in code:
            raise Exception(f"Blocked unsafe keyword: {word}")

    return True