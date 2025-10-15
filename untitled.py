import os, subprocess

def running_from_docker():
    # result = os.popen("docker ps --filter name=redis --format '{{.Names}}'").read().strip()
    result = os.popen("docker ps --filter name=redis --format '{{.Names}}'").read().strip()
    return bool(result)
print(f"redis is running from docker: {running_from_docker()}")

def running_from_local():
    try:
        # result = subprocess.run(['redis-cli','ping'], capture_output=True, text=True)
        result = subprocess.run(['redis-cli', 'ping'], capture_output=True, text=True)
        return result.stdout.strip() == 'PONG'
    except FileNotFoundError:
        return False
print(f"redis is running from local: {running_from_local()}")