from google import genai
types = genai.types

# Schema for get_files_info.py
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={},
        required=[]
    )
)

# Schema for get_file_content.py
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of a specific file in the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "filename": types.Schema(
                type=types.Type.STRING,
                description="The name of the file to retrieve."
            )
        },
        required=["filename"]
    )
)

# Schema for write_file.py
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file in the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "filename": types.Schema(
                type=types.Type.STRING,
                description="The name of the file to write to."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write into the file."
            )
        },
        required=["filename", "content"]
    )
)

# Schema for run_python.py
schema_run_python_file = types.FunctionDeclaration(
    name="run_python",
    description="Runs a Python file in the working directory and returns its output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "filename": types.Schema(
                type=types.Type.STRING,
                description="The Python file to run."
            )
        },
        required=["filename"]
    )
)
