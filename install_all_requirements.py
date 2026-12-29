import os
import subprocess
import sys

apps = ["app1", "app2", "app3", "app4", "app5"]

for app in apps:
    try:
        print(f"\nInstalling packages for {app}")

        venv_python = os.path.join("apps", app, "venv", "Scripts", "python.exe")

        requirements = os.path.join("apps", app, "requirements.txt")

        if not os.path.exists(venv_python):
            raise FileNotFoundError(f"Virtual environment not found: {app}")

        if not os.path.exists(requirements):
            raise FileNotFoundError(f"Requirements file not found: {app}")

        subprocess.run(
            [venv_python, "-m", "pip", "install", "-r", requirements], check=True
        )

    except FileNotFoundError as e:
        print("File Error:", e)

    except subprocess.CalledProcessError as e:
        print("Installation Error:", e)

    except OSError as e:
        print("Operating System Error:", e)

    else:
        print(f"{app}: Packages installed successfully")

    finally:
        print(f"Finished processing {app}")

print("\nAll application installation attempts completed.")
