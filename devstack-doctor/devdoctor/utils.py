import subprocess

def run_command(command):
    try:
        result=subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )
        result.stdout.strip()
    except Exception:
        return None