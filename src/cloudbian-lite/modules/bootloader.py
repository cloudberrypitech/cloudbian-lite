import pyfiglet, sys, time, os, subprocess
standard_duration = 0.01  # 0.01 Duration Recommended
def bootscreen(duration=standard_duration):
    """
    Print a Ascii Letter formatted message after bootup, indicating the initialization of the machine.
    """
    format = pyfiglet.figlet_format("Cloudbian Lite")
    for letter in format:
        sys.stdout.flush()
        sys.stdout.write(letter)
        time.sleep(duration)

def updatecheck(parameter=True):
    """
    Check for updates and install if required.
    """
    if parameter:
        try:
            subprocess.run('cd cloudbian-lite/src/cloudbian-lite; rm updates.txt curl -O https://github.com/cloudberrypitech/cloudbian-lite/updates.txt;')
        except Exception as e:
            print(f"Error: {e}. Update file download failed")
    else:
        print("Auto-update disabled, skipping update check")
