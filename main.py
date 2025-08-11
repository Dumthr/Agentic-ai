import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Import schemas and functions
from functions.schemas import (
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file
)
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python import run_python
from functions.write_file import write_file

# Load environment variables
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# System prompt guiding the LLM's behavior
system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan.
You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory.
Do NOT include the working directory (like "calculator/") in paths you return.
"""

# Available tools exposed to the LLM
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file
    ]
)

# Map function names to their implementations
function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python,
    "write_file": write_file
}

def call_function(function_call_part, verbose=False):
    function_name = function_call_part.function_call.name
    function_args = dict(function_call_part.function_call.args)

    # Normalize file_path if exists to avoid duplication issues
    if "file_path" in function_args:
        function_args["file_path"] = function_args["file_path"].lstrip("./")
        if function_args["file_path"].startswith("calculator/"):
            function_args["file_path"] = function_args["file_path"][len("calculator/"):]

    # Always add working directory for functions that require it
    function_args["working_directory"] = "./calculator"

    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")

    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"}
                )
            ]
        )

    # Call the actual function with kwargs
    result = function_map[function_name](**function_args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result}
            )
        ]
    )

def main():
    if len(sys.argv) < 2:
        print("Error: Prompt not provided")
        sys.exit(1)

    args = sys.argv[1:]
    verbose = False
    if "--verbose" in args:
        verbose = True
        args.remove("--verbose")

    if not args:
        print("Error: Prompt not provided")
        sys.exit(1)

    user_prompt = " ".join(args)
    if verbose:
        print(f"[verbose] Constructed prompt: {user_prompt}")

    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    max_iterations = 20
    iteration = 0

    try:
        while iteration < max_iterations:
            if verbose:
                print(f"\n[verbose] Iteration {iteration + 1}")

            response = client.models.generate_content(
                model="gemini-2.0-flash-001",
                contents=messages,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    tools=[available_functions]
                )
            )

            candidate = response.candidates[0]
            content = candidate.content

            # Extract all text parts without function calls (final text response)
            text_parts = [part.text for part in content.parts if part.text and not part.function_call]

            if text_parts:
                final_text = "\n".join(text_parts)
                print("Final response:")
                print(final_text)
                break

            # If function calls exist, call them and add their responses to messages
            if content.parts:
                for part in content.parts:
                    if part.function_call:
                        function_call_result = call_function(part, verbose=verbose)

                        # Append the function call message and the tool response message to messages
                        messages.append(content)
                        messages.append(function_call_result)

                        if verbose:
                            print(f"-> {function_call_result.parts[0].function_response.response}")

            else:
                # No parts and no text => break to avoid infinite loop
                break

            iteration += 1

        else:
            print("Reached max iterations without a final answer.")

    except Exception as e:
        print(f"Error during interaction: {e}")

if __name__ == "__main__":
    main()
