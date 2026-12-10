import pyfiglet
import sys
import time
import bootloader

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
    Launch any app developed by Cloudberry Pi Foundations
    Launch the app using any pip starting with cloudpifoundations and originating from https://github.com/cloudberrypitech/.
    Use any package using the 'app' argument to automatically launch the app without any extra arguments.
    """
    app.run()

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

def run_preinstalledapps():
    """
    Run the apps which are prebaked/preinstalled into a system and are available in files instead of packages.
    These apps come preprogrammed with specific names which need to be addressed in the 'app' argument, instead of giving a specified function or path
    Always use the '.py' extension in the end to ensure that your script will run flawlessly.
    """