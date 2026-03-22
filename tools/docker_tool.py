import docker
from utils.logger import log, success, error

client = docker.from_env()

def build_image(path, tag):
    log(f"Building Docker image: {tag}")

    try:
        image, logs = client.images.build(path=path, tag=tag)
        for chunk in logs:
            if "stream" in chunk:
                print(chunk["stream"], end="")
        success("Docker image built")
        return image
    except Exception as e:
        error(f"Build failed: {e}")
        raise

def run_container(image_tag, ports=None):
    log(f"Running container from {image_tag}")

    try:
        container = client.containers.run(
            image_tag,
            detach=True,
            ports=ports or {}
        )
        success(f"Container started: {container.id[:12]}")
        return container
    except Exception as e:
        error(f"Run failed: {e}")
        raise

def stream_logs(container):
    log("Streaming logs...\n")
    for line in container.logs(stream=True):
        print(line.decode(), end="")