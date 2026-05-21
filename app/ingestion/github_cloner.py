from git import Repo
import os
import shutil
import stat
import time

from app.config import BASE_REPO_DIR
from app.utils.helpers import ensure_dir


def remove_readonly(func, path, _):
    """
    Clear readonly flag and retry deletion
    """
    os.chmod(path, stat.S_IWRITE)
    func(path)


def clone_repository(repo_url: str):

    ensure_dir(BASE_REPO_DIR)

    repo_name = repo_url.split("/")[-1]

    repo_path = os.path.join(BASE_REPO_DIR, repo_name)

    # Remove existing repo safely
    if os.path.exists(repo_path):

        try:
            shutil.rmtree(
                repo_path,
                onerror=remove_readonly
            )

            time.sleep(1)

        except Exception as e:
            print(f"Failed to delete old repo: {e}")

    # Clone fresh repository
    Repo.clone_from(repo_url, repo_path)

    return repo_path