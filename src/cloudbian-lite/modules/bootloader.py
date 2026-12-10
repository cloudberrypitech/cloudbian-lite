import pyfiglet, sys, time, subprocess, networkconnect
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

def updatecheck(auto_update=True):
    """
    Check for updates and install if required.
    """
    if auto_update and networkconnect.network_connected():
        subprocess.run("curl -O https://github.com/cloudberrypitech/cloudbian-lite/updates.txt")
        
    else:
        print(f"Autoupdate skipped. Current setting: {auto_update}")
if __name__ == "__main__":
    updatecheck()