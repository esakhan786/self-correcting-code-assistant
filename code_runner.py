import subprocess


def run_python_code(filename: str = "generated_code.py"):
    try:
        result = subprocess.run(
            ["python", filename],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            return {
                "success": True,
                "output": result.stdout,
                "error": ""
            }
        else:
            return {
                "success": False,
                "output": result.stdout,
                "error": result.stderr
            }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "output": "",
            "error": "Code execution timed out."
        }

    except Exception as e:
        return {
            "success": False,
            "output": "",
            "error": str(e)
        }