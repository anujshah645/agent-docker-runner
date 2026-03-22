from tools.git_tool import clone_repo
from tools.docker_tool import build_image, run_container, stream_logs
from core.analyzer import has_dockerfile
from utils.logger import log, error

def run_repo(repo_url):
    # Step 1: Clone
    repo_path = clone_repo(repo_url)

    # Step 2: Check Dockerfile
    if not has_dockerfile(repo_path):
        error("No Dockerfile found. (MVP limitation)")
        return

    # Step 3: Build
    tag = repo_url.split("/")[-1].replace(".git", "").lower()
    build_image(repo_path, tag)

    # Step 4: Run
    container = run_container(tag)

    # Step 5: Logs
    stream_logs(container)