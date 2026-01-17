from google.genai import types
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads file contents if the file exists",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read file from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs python file if it exists.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file path to execute from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file."
            )
        },
    ),
)
"""
schema_call_function = types.FunctionDeclaration(
    name="call_function",
    description="Calls one of the other functions",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "functions_call": types.Schema(
                type=types.FunctionCall,
                description="Functioncall including name and args.",
            ),
        },
    ),
)
"""


MAX_CHARS=10000
available_functions = types.Tool(
    function_declarations=[schema_get_files_info,schema_get_files_content,schema_run_python_file,schema_write_file],
)