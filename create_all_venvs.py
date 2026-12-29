import os
import venv

apps = ["app1", "app2", "app3", "app4", "app5"]

for app in apps:

    try:
        print(f"\nCreating virtual environment for {app}")

        app_path = os.path.join("apps", app)

        requirements = os.path.join(app_path, "requirements.txt")

        venv_path = os.path.join(app_path, "venv")

        if not os.path.isdir(app_path):
            raise FileNotFoundError(f"{app_path} not found")

        venv.create(venv_path, with_pip=True)

        print(f"{app} virtual environment created successfully")

    except FileNotFoundError as e:
        print("File Error:", e)

    except PermissionError as e:
        print("Permission Error:", e)

    except OSError as e:
        print("Operating System Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)

    else:
        print(f"{app} setup completed successfully")

    finally:
        print(f"Finished processing {app}")

print("\nAll five application environments processed.")
