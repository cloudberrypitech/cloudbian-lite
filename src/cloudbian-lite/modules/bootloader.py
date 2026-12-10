import pyfiglet, sys, time, subprocess, networkconnect
standard_duration = 0.01  # 0.01 Duration Recommended
class run:
    def __init__(self):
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
            def networkconnected():
                if networkconnect.network_connected(): 
                    return "Network Connected"
                else: 
                    return "Network Disconnected"
            def autoupdate_setting():
                if auto_update:
                    return "On"
                else:
                    return "Off"
            
            if auto_update and networkconnect.network_connected():
                subprocess.run("curl -O https://github.com/cloudberrypitech/cloudbian-lite/updates.txt")
            
            else:
                print(f"Auto Update Skipped.\nNetwork Status: {networkconnected()}\nAutoUpdate Setting Configured: {autoupdate_setting()}")
        bootscreen()
        updatecheck()


class SeperateRun:
    def __init__(self):
        pass
    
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
        def networkconnected():
            if networkconnect.network_connected(): 
                return "Network Connected"
            else: 
                return "Network Disconnected"
        def autoupdate_setting():
            if auto_update:
                return "On"
            else:
                return "Off"
        
        if auto_update and networkconnect.network_connected():
            subprocess.run("curl -O https://github.com/cloudberrypitech/cloudbian-lite/updates.txt")
        
        else:
            print(f"Auto Update Skipped.\nNetwork Status: {networkconnected()}\nAutoUpdate Setting Configured: {autoupdate_setting()}")