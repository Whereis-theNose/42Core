import sys
import os
import site


def matrix_check() -> bool:
    if sys.prefix != sys.base_prefix:
        return True
    return False


def env_name() -> str:
    venv_path = os.environ.get('VIRTUAL_ENV')

    if venv_path:
        venv_name = os.path.basename(venv_path)
        return venv_name
    return "Error fetching venv name!"


if __name__ == "__main__":

    if matrix_check():
        print("\nMATRIX STATUS: Welcome to the construct\n")

        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {env_name()}")
        print(f"Environment Path: {os.environ.get('VIRTUAL_ENV')}\n")

        print(
            "SUCCESS: You're in an isolated environment!\n"
            "Safe to install packages without affecting\n"
            "the global system."
            )

        print(f"Package installation path:\n{site.getsitepackages()}")

    else:
        print("\nMATRIX STATUS: You're still plugged in\n")

        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n")

        print(
            "WARINING: You're in the global environment!\n"
            "The machines can see everything you install.\n"
            )

        print(
            "To enter the construct, run:\n"
            "python3 -m venv matrix_env(or insert your name)\n"
            "source matrix_env/bin/activate     # On Unix\n"
            "matrix_env\\Scripts\\activate      # on Windows\n"
            "\nThen run this program again."
        )
