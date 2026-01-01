# %Copy 2023-2026 SimpleCarrot42 
import asyncio
from bleak import BleakScanner
import subprocess
import time

RSSI_TRESHOLD = -85 # calibrate this or leave it as is should cover a radius of 1,5 m around the main device.
MAC = "B0:4A:B4:A2:01:17"

async def _get_ble_rssi_async(mac: str, timeout: float = 3.0) -> int | None:
    devices = await BleakScanner.discover(timeout=timeout, return_adv=True)

    mac_upper = mac.upper()
    for device, adv in devices.values():
        if device.address.upper() == mac_upper:
            return adv.rssi
    return None 

def get_ble_rssi(mac: str, timeout: float = 3.0):
    rssi = asyncio.run(_get_ble_rssi_async(mac, timeout))
    if rssi is not None:
        return rssi

def send_notification(title, message):
    """Sends a GNOME desktop notification."""
    try:
        subprocess.run(["notify-send", title, message,"-a", "WalkAway Lock", "-i", "auth-fingerprint-symbolic"])
    except Exception as e:
        print(f"Notification error: {e}")

def is_screen_locked():
    """Checks GNOME's DBus to see if the lock screen is active."""
    try:
        command = [
            "gdbus", "call", "--session", 
            "--dest", "org.gnome.ScreenSaver", 
            "--object-path", "/org/gnome/ScreenSaver", 
            "--method", "org.gnome.ScreenSaver.GetActive"
        ]
        result = subprocess.run(command, capture_output=True, text=True)
        return "true" in result.stdout.lower()
    except Exception as e:
        print(f"Error checking lock status: {e}")
        return False

while True:
    rssi = get_ble_rssi(MAC)
    print(rssi)
    if rssi is not None:
        print(rssi)
        if rssi < RSSI_TRESHOLD and is_screen_locked() == False:
            print("To far locking")
            subprocess.run(["loginctl", "lock-session"])
            send_notification("WalkAway", "Signal lost. Locking system...")
            time.sleep(10)
            
