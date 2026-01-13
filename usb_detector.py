# usb_detector.py

from device_profile import USBDevice

def detect_usb():
    print("USB Inserted (Simulated Event)")

    return USBDevice(
        vendor_id="SanDisk",
        product_id="CruzerBlade",
        device_type="Storage"
    )
