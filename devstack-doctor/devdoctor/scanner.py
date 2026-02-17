from .utils import run_command
from .port_checker import check_port

def check_python():
    version = run_command("python --version")
    return version if version else "Python not found"

def check_node():
    version = run_command("node --version")
    return version if version else "Node not found"

def check_git():
    version = run_command("git --version")
    return version if version else "Git not found"

def check_docker():
    version = run_command("docker --version")
    return version if version else "Docker not found"

def check_port_status(port):
    in_use,pid=check_port(port)
    if in_use:
        return f"Port {port} is in use (PID {pid})"
    return f"Port {port} is free"