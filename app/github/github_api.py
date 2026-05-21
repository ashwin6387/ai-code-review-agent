from github import Github
from app.config import GITHUB_TOKEN


def get_github_client():
    return Github(GITHUB_TOKEN)