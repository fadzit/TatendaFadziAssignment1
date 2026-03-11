# ---------- Base Class: SmartDevice ----------
# This class represents a generic smart device.
# It defines a reset() method that can be overridden by subclasses.
class SmartDevice:
    def __init__(self, device_id):
        self.device_id = device_id

    # Base reset method
    def reset(self):
        print(f"{self.device_id}: Performing generic device reset...")


# ---------- Subclass: SmartLight ----------
# This subclass represents a specific type of smart device (a smart light).
# It overrides the reset() method to provide light-specific reset behavior.
class SmartLight(SmartDevice):
    def __init__(self, device_id, brightness=100):
        super().__init__(device_id)
        self.brightness = brightness

    # Overridden reset method
    def reset(self):
        self.brightness = 50  # default brightness after reset
        print(f"SmartLight {self.device_id} reset: brightness set to {self.brightness}%.")


# ---------- Function: reset_all_devices ----------
# This function demonstrates POLYMORPHISM.
# It iterates through a list of devices (SmartDevice and SmartLight objects).
# Each object responds to .reset() according to its own implementation.
def reset_all_devices(devices_list):
    for device in devices_list:
        device.reset()


# ---------- Example Usage ----------
# This block shows how polymorphism works in practice.
# Both SmartDevice and SmartLight objects are placed in the same list.
# The reset_all_devices() function calls .reset() on each without knowing their types.
d1 = SmartDevice("Themostat001")
d2 = SmartLight("LoungeLight001", brightness=80)
d3 = SmartLight("BedroomLight002", brightness=30)

devices = [d1, d2, d3]

reset_all_devices(devices)
