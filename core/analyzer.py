import os

def has_dockerfile(repo_path):
    return os.path.exists(os.path.join(repo_path, "Dockerfile"))