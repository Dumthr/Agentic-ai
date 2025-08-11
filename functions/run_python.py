from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file with optional args.",
    parameters={
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "Relative path to the python file to run."
            },
            "args": {
                "type": "array",
                "description": "List of arguments to pass to the python file.",
                "items": {"type": "string"},
                "default": []
            },
            "working_directory": {
                "type": "string",
                "description": "The base working directory."
            }
        },
        "required": ["file_path", "working_directory"]
    }
)

def run_python(file_path: str, args: list = [], working_directory: str = "."):
    import subprocess
    import os

    full_path = os.path.join(working_directory, file_path)

    try:
        process = subprocess.run(
            ["python3", full_path] + args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True,
        )
        return f"STDOUT:\n{process.stdout}\nSTDERR:\n{process.stderr}"
    except subprocess.CalledProcessError as e:
        return f"STDOUT:\n{e.stdout}\nSTDERR:\n{e.stderr}\nProcess exited with code {e.returncode}"
    except Exception as e:
        return str(e)
