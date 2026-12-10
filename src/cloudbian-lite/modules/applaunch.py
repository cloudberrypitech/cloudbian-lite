import pyfiglet
import sys
import time
import subprocess
import importlib
from pathlib import Path


def launchexternalapp(app, appname, pathshow=False, intro=False):
    """
    Launch an app externally which is built in the .py format instead of in a package. 
    Use the 'app' argument to launch a specific app. Insert the path of the .py into the 'app' argument. 
    Use the 'intro' argument to launch the app with a startup ascii format display. Use the 'appname' argument to define the name of the application. 
    Use the pathshow argument to also display the path of the app while launching.
    """
    def introfunction():
        for letter in pyfiglet.figlet_format(appname):
            sys.stdout.flush()
            sys.stdout.write(letter)
            time.sleep(0.01)
        time.sleep(2)
        print("")
    if pathshow:
        if intro:
            introfunction()
        print(f"Launching {appname} at path {app}...")
    else:
        if intro:
            introfunction()
        print(f"Launching {appname}...")

def launchinternalapp(app):
    """
    Launch any app developed by Cloudberry Pi Foundations.
    Dynamically imports an installed pip package by name and calls its run() function.
    """
    if not app.startswith("cloudpifoundations"):
        app = f"cloudpifoundations_{app}"

    try:
        app_module = importlib.import_module(app)
        if hasattr(app_module, "run") and callable(app_module.run):
            app_module.run()
        else:
            print(f"Error: '{app}' does not have a valid run() function.")

    except ModuleNotFoundError:
        print(f"Error: App '{app}' is not installed. Please install it via pip first.")
    except Exception as e:
        print(f"Failed to launch '{app}': {e}")


def runinstalledapp(app, titlescreen=True):
    """
    Launch any app developed by the community.
    Launch the app using any pip package starting with 'cloudlite-' and originating from any user's *github* repository.
    Use any package using the 'app' argument to launch the app with a few parameters.
    """
    if titlescreen:
        def introfunction():
            for letter in pyfiglet.figlet_format(app):
                sys.stdout.flush()
                sys.stdout.write(letter)
                time.sleep(0.01)
            time.sleep(2)
            print("")
        introfunction()
    print(f"Launching {app}...")

def run_preinstalledapps(app="file_explorer.py"):
    """
    Runs a preinstalled app script and pauses the OS until the app exits.
    """
    if not app.endswith(".py"):
        app += ".py"

    app_path = Path(__file__).parent / app

    if not app_path.exists():
        print(f"Error: App '{app}' not found.")
        return

    try:
        subprocess.run([sys.executable, str(app_path)], check=False)
    except Exception as e:
        print(f"Failed to launch {app}: {e}")
