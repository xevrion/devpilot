import os
import re
import subprocess


def read_file(path):
    if not os.path.exists(path):
        return f"Error: File not found: {path}"
    with open(path, 'r') as f:
        return f.read()


def run_command(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        return f"Error: {result.stderr.strip()}"
    return result.stdout.strip()


def search_codebase(pattern):
    matches = []
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ['venv', '.git', '__pycache__']]
        for file in files:
            if file.endswith('.py'):
                filepath = os.path.join(root, file)
                with open(filepath, 'r') as f:
                    for i, line in enumerate(f.readlines(), 1):
                        if re.search(pattern, line):
                            matches.append(f"{filepath}:{i}: {line.strip()}")
    return "\n".join(matches) if matches else "No matches found"


def write_file(path, content):
    try:
        dir_name = os.path.dirname(path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
        with open(path, 'w') as f:
            f.write(content)
        return f"Successfully wrote to {path}"
    except Exception as e:
        return f"Error writing file: {str(e)}"