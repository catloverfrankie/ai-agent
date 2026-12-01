import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        direc = os.path.abspath(working_directory)
        target = os.path.normpath(os.path.join(direc, directory))
        valid = os.path.commonpath([direc, target]) == direc
        if not valid:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target):
            return f'Error: "{directory}" is not a directory'
        contents = os.listdir(target)
        ls = []
        for file in contents:
            ls.append(
                f"- {file}: file_size={os.path.getsize(os.path.join(target, file))} bytes, is_dir={os.path.isdir(os.path.join(target, file))}"
            )
        return "\n".join(ls)

    except Exception as e:
        return f"Error: {e}"
