import os
from config import MAX_CHARACTERS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads a file up to 10,000 characters, finds said file through passed in working_directory, and file_path parameters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to read from, relative to the working directory",
                }
            },
            "required": "[file_path]",
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        direc = os.path.abspath(working_directory)
        full = os.path.normpath(os.path.join(direc, file_path))
        valid = os.path.commonpath([direc, full]) == direc
        if not valid:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(full) as f:
            read = f.read(MAX_CHARACTERS)
            content = f"{read}"
            if f.read(1):
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters]'
                )
        return content
    except Exception as e:
        return f"Error: {e}"
