from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="List files and directories in a given path.",
    parameters={
        "type": "object",
        "properties": {
            "working_directory": {
                "type": "string",
                "description": "The directory to list files from."
            }
        },
        "required": ["working_directory"]
    }
)

def get_files_info(working_directory: str):
    import os
    try:
        files = os.listdir(working_directory)
        return files
    except Exception as e:
        return str(e)
