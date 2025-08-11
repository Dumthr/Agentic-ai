from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write contents to a file.",
    parameters={
        "type": "object",
        "properties": {
            "filename": {
                "type": "string",
                "description": "The filename to write to."
            },
            "contents": {
                "type": "string",
                "description": "Contents to write into the file."
            },
            "working_directory": {
                "type": "string",
                "description": "The base working directory."
            }
        },
        "required": ["filename", "contents", "working_directory"]
    }
)

def write_file(filename: str, contents: str, working_directory: str):
    import os
    try:
        full_path = os.path.join(working_directory, filename)
        with open(full_path, "w") as f:
            f.write(contents)
        return f"Successfully wrote to {filename}"
    except Exception as e:
        return str(e)
