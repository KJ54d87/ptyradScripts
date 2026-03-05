import subprocess

def run_params(param_file):
    subprocess.run(["ptyrad", "run", "--params_path", str(param_file)])