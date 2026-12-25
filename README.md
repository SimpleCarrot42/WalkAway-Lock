# WalkAway-Lock

Locks your laptop automatically when your trusted Bluetooth device walks out of range.

![Python](https://img.shields.io/badge/Python-202020?style=flat-square&logo=python&logoColor=white)
![Bluetooth LE](https://img.shields.io/badge/Bluetooth-LE%20RSSI-202020?style=flat-square&logo=bluetooth&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-202020?style=flat-square)

## How it works

WalkAway-Lock scans for a paired Bluetooth device in a loop. When that device's RSSI drops below a threshold and the screen is not locked yet, it locks the session with `loginctl` and sends a desktop notification.

## Requirements

- Linux with GNOME (`loginctl`, `gdbus`, `notify-send`)
- Python 3.10+
- [bleak](https://github.com/hbldh/bleak): `pip install bleak`

## Configuration

Edit the constants at the top of `main.py`:

```python
RSSI_TRESHOLD = -85  # lower = closer; -85 covers roughly 1.5 m around the laptop
MAC = "XX:XX:XX:XX:XX:XX"  # MAC address of your trusted device
```

- `RSSI_TRESHOLD` is the signal-strength cutoff — calibrate it for your device and environment.
- `MAC` is the address of the device that keeps the laptop unlocked. Replace the value with your own device's address.
- Each scan takes about 3 seconds, so locking happens with roughly a 3-second latency.

## Usage

```sh
python main.py
```

### Top-bar toggle (GNOME)

To start and stop the script from the GNOME top bar, install the [Custom Command Toggle](https://extensions.gnome.org/extension/7012/custom-command-toggle/) extension and point it at the script.

<p align="center">
  <img width="360" alt="Custom Command Toggle settings" src="https://github.com/user-attachments/assets/80e108fa-4090-4d65-a3d1-11f1b24d955f" />
  <img width="340" alt="Top bar icon" src="https://github.com/user-attachments/assets/0e6d7f72-2462-4b38-9691-b3ceb533632c" />
</p>

## Limitations

This is a convenience feature, not a bulletproof lock. It depends on BLE signal stability and GNOME's lock screen — test it before relying on it.

## License

MIT — see [LICENSE](LICENSE).
