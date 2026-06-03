def clean_code(code: str) -> str:
    code = code.strip()

    if code.startswith("```python"):
        code = code.replace("```python", "", 1)

    if code.startswith("```"):
        code = code.replace("```", "", 1)

    if code.endswith("```"):
        code = code[:-3]

    return code.strip()


def save_code_to_file(code: str, filename: str = "generated_code.py"):
    with open(filename, "w", encoding="utf-8") as file:
        file.write(code)