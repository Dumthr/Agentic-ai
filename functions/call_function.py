def call_function(function_call_part, verbose=False):
    function_name = function_call_part.function_call.name
    function_args = dict(function_call_part.function_call.args or {})

    # Clean up file_path if present
    if "file_path" in function_args:
        function_args["file_path"] = function_args["file_path"].lstrip("./")
        if function_args["file_path"].startswith("calculator/"):
            function_args["file_path"] = function_args["file_path"][len("calculator/"):]

    # Inject working directory
    function_args["working_directory"] = "./calculator"

    if verbose:
        print(f"Calling function: {function_name}({function_args})")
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

    # Call the function with all args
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
