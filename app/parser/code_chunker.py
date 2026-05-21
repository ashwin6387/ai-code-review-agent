from app.config import MAX_CHUNK_LINES


def chunk_code(code: str):
    lines = code.split("\n")

    chunks = []

    for i in range(0, len(lines), MAX_CHUNK_LINES):
        chunk = "\n".join(lines[i:i + MAX_CHUNK_LINES])
        chunks.append(chunk)

    return chunks