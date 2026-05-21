from app.github.github_api import get_github_client


def post_pr_comment(repo_name, pr_number, body):

    github_client = get_github_client()

    repo = github_client.get_repo(repo_name)

    pr = repo.get_pull(pr_number)

    pr.create_issue_comment(body)