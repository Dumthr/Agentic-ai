from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the content of a file.",
    parameters={
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "Relative path to the file."
            },
            "working_directory": {
                "type": "string",
                "description": "The base working directory."
            }
        },
        "required": ["file_path", "working_directory"]
    }
)

def get_file_content(file_path: str, working_directory: str):
    import os
    try:
        full_path = os.path.join(working_directory, file_path)
        with open(full_path, "r") as f:
            return f.read()
    except Exception as e:
        return str(e)
