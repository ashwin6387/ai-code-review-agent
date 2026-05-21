import re


def validate_github_url(url: str):
    pattern = r"https://github.com/.+/.+"
    return re.match(pattern, url)