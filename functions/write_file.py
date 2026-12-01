import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Takes a filepath relative to the working directory, and write content into file, replacing all the text previously in file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "str",
                    "description": "file path relative to the working_directory",
                },
                "content": {
                    "type": "str",
                    "description": "content to write in to file, replaces all text already present in file",
                },
            },
            "required": "[file_path, content]",
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        direc = os.path.abspath(working_directory)
        full = os.path.normpath(os.path.join(direc, file_path))
        valid = os.path.commonpath([direc, full]) == direc
        if not valid:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(full):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w") as f:
            f.write(content)
        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: {e}"
