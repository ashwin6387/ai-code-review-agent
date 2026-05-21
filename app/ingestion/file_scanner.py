import os
from app.constants import IGNORE_DIRS
from app.config import SUPPORTED_EXTENSIONS


def scan_repository(repo_path):
    code_files = []

    for root, dirs, files in os.walk(repo_path):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

        for file in files:
            if any(file.endswith(ext) for ext in SUPPORTED_EXTENSIONS):
                code_files.append(os.path.join(root, file))

    return code_files