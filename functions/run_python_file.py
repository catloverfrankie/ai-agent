import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "takes a filepath relative to the working directory, checks if its a runnable python file, and runs the file with args as parameters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "str",
                    "description": "file path to the file relative to the working directory",
                },
                "args": {
                    "type": "array[string]",
                    "description": "arguments to pass in to the called function",
                },
            },
            "required": "[file_path, args]",
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        direc = os.path.abspath(working_directory)
        full = os.path.normpath(os.path.join(direc, file_path))
        valid = os.path.commonpath([direc, full]) == direc
        if not valid:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(full):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not full.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", full]
        if args:
            command.extend(args)
        output = ""

        completedSub = subprocess.run(
            command, text=True, timeout=30, capture_output=True, cwd=direc
        )
        if completedSub.returncode != 0:
            output += f"Process exited with code {completedSub.returncode}\n"
        if len(completedSub.stdout) == 0 and len(completedSub.stderr) == 0:
            output += "No output produced"
        if completedSub.stdout:
            output += f"STDOUT: {completedSub.stdout}\n"
        if completedSub.stderr:
            output += f"STDERR: {completedSub.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
