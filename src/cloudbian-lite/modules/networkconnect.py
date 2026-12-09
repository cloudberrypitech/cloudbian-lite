import platform
import re
import socket
import subprocess


def network_connected(timeout=3):
    try:
        with socket.create_connection(("8.8.8.8", 53), timeout=timeout):
            return True
    except OSError:
        return False


def dbm_to_percent(dbm):
    if dbm <= -100:
        return 0
    if dbm >= -50:
        return 100
    return 2 * (dbm + 100)


def get_linux_networks():
    networks = []
    try:
        cmd = ["nmcli", "-t", "-f", "SSID,SIGNAL", "dev", "wifi", "list"]
        output = subprocess.check_output(cmd, text=True, stderr=subprocess.DEVNULL)

        for line in output.splitlines():
            if not line.strip():
                continue
            ssid, signal = line.rsplit(":", 1)
            if ssid:
                networks.append({
                    "SSID": ssid.replace(r"\:", ":"),
                    "Signal Rate": f"{signal}%"
                })
    except FileNotFoundError:
        print("Error: 'nmcli' not found. Ensure NetworkManager is installed.")
    except subprocess.CalledProcessError as e:
        print(f"Linux Wi-Fi scan failed: {e}")

    return networks


def get_macos_wifi_interface():
    try:
        output = subprocess.check_output(["networksetup", "-listallhardwareports"], text=True)
        match = re.search(r"Hardware Port: Wi-Fi\s+Device: (\w+)", output)
        if match:
            return match.group(1)
    except subprocess.CalledProcessError:
        pass
    return "en0"


def get_macos_networks():
    networks = []
    iface = get_macos_wifi_interface()

    try:
        # 1. Get all saved networks (top one is the active connection)
        pref_output = subprocess.check_output(
            ["networksetup", "-listpreferredwirelessnetworks", iface],
            text=True,
            stderr=subprocess.DEVNULL,
        )
        saved_ssids = [line.strip() for line in pref_output.splitlines()[1:] if line.strip()]

        # 2. Get active signal rate from system_profiler
        active_signal = "Unknown"
        sp_output = subprocess.check_output(
            ["system_profiler", "SPAirPortDataType"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
        in_current = False
        for line in sp_output.splitlines():
            stripped = line.strip()
            if stripped == "Current Network Information:":
                in_current = True
            elif stripped == "Other Local Wi-Fi Networks:":
                break
            elif in_current and stripped.startswith("Signal / Noise:"):
                match = re.search(r"(-?\d+)\s*dBm", stripped)
                if match:
                    active_signal = f"{dbm_to_percent(int(match.group(1)))}%"
                break

        for idx, ssid in enumerate(saved_ssids):
            networks.append({
                "SSID": ssid,
                "Signal Rate": active_signal if idx == 0 else "Saved (Out of Range / Unknown)"
            })
    except subprocess.CalledProcessError as e:
        print(f"macOS Wi-Fi check failed: {e}")

    return networks


def get_available_networks():
    os_name = platform.system()
    if os_name == "Linux":
        return get_linux_networks()
    elif os_name == "Darwin":
        return get_macos_networks()
    else:s
        raise NotImplementedError(f"Unsupported operating system: {os_name}")


if __name__ == "__main__":
    print(f"Internet Connected: {network_connected()}\n")

    available_networks = get_available_networks()
    if not available_networks:
        print("No Wi-Fi networks found.")
    else:
        for network in available_networks:
            print(f"{network['SSID']} - Signal Rate: {network['Signal Rate']}")
