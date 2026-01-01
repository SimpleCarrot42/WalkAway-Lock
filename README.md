# WalkAway-Lock
A simple script that detectes if you preset device and **locks** your **main device** (*That will be your laptop*) **when** the preset device is **out of range**. The script works via measuring the **Bluetooth RSSI** of the preset device, for this purpose the **bleak** library is used. The update time isn't the best but it works very well with the **latency of about 3 seconds.**

## Instalation and setup

The code depends on several libraries, specifily the following: **bleak,asycio,subprocess,time** wich have to be installed.

```pip install bleak asycio subprocess time```

Then we need set the script to mach our specific case.

```
RSSI_TRESHOLD = -85 # calibrate this or leave it as is should cover a radius of 1,5 m around the main device.
MAC = "XX:XX:XX:XX:XX:XX"
```
Once the scipt work in the terminal we can move into integrating it into our system, this procedure is specific for **GNOME 43 and above**. For simple and easy to execute integration into the top left menu we will use this extension:

```https://extensions.gnome.org/extension/7012/custom-command-toggle/```

Once this extension installs we will set it up likewise:

<img width="450" height="400 " alt="image" src="https://github.com/user-attachments/assets/80e108fa-4090-4d65-a3d1-11f1b24d955f" />

Then we should be able to see this icon in the top menu:

<img width="424" height="523" alt="image" src="https://github.com/user-attachments/assets/0e6d7f72-2462-4b38-9691-b3ceb533632c" />

### Congratulations

You just got yourself a nice security feature that **isn't** **bulletproof** but works and you don't have to worry about leaving your laptop unlocked at Hackthons or public events. If you liked this consider sharing, if you found a way to improve it, feel free to do so! 

