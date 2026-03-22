import os
from git import Repo
from utils.logger import log, success

def clone_repo(repo_url, base_dir="workspace"):
    os.makedirs(base_dir, exist_ok=True)

    repo_name = repo_url.split("/")[-1].replace(".git", "")
    repo_path = os.path.join(base_dir, repo_name)

    if os.path.exists(repo_path):
        log(f"Repo already exists: {repo_path}")
        return repo_path

    log(f"Cloning {repo_url}...")
    Repo.clone_from(repo_url, repo_path)

    success("Repo cloned")
    return repo_path