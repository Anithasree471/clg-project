# device_profile.py

class USBDevice:
    def __init__(self, vendor_id, product_id, device_type):
        self.vendor_id = vendor_id
        self.product_id = product_id
        self.device_type = device_type

    def get_info(self):
        return {
            "vendor_id": self.vendor_id,
            "product_id": self.product_id,
            "device_type": self.device_type
        }
