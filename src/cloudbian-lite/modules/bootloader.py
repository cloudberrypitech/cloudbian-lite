import pyfiglet, sys, time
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