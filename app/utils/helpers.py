import os


def read_file(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)