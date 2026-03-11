import json
from abc import ABC, abstractmethod

# ---------- Base Class ----------
class Drone(ABC):
    def __init__(self, drone_id: str):
        self.drone_id = drone_id
        self._internal_temperature = 25.0   # protected attribute
        self.__battery_level = 100          # private attribute

    # Abstract method (must be implemented by subclasses)
    @abstractmethod
    def Maps(self, destination: str):
        pass

    # Concrete method
    def update_battery(self, consumption: int):
        self.__battery_level = max(0, self.__battery_level - consumption)

    # Encapsulation: read-only property
    @property
    def battery_level(self):
        return self.__battery_level

    @property
    def internal_temperature(self):
        return self._internal_temperature


# ---------- Sensor System ----------
class Sensor(ABC):
    @abstractmethod
    def read_data(self):
        pass

class Lidar(Sensor):
    def read_data(self):
        return "Lidar scanning terrain..."

class GPS(Sensor):
    def read_data(self):
        return "GPS coordinates acquired."


# ---------- Subclass ----------
class DeliveryDrone(Drone):
    def __init__(self, drone_id: str, brand: str):
        super().__init__(drone_id)
        self.brand = brand
        self.sensors = []   # modular sensor system

    def Maps(self, destination: str):
        print(f"[{self.drone_id}] Navigating to {destination} using advanced delivery logic.")

    def add_sensor(self, sensor: Sensor):
        self.sensors.append(sensor)

    def use_sensors(self):
        for sensor in self.sensors:
            print(sensor.read_data())

    # ---------- Serialization ----------
    def serialize_state(self, filename: str):
        state = {
            "drone_id": self.drone_id,
            "brand": self.brand,
            "battery_level": self.battery_level,
            "internal_temperature": self.internal_temperature,
            "sensors": [sensor.__class__.__name__ for sensor in self.sensors]
        }
        with open(filename, "w") as f:
            json.dump(state, f, indent=4)

    @classmethod
    def reboot(cls, filename: str):
        with open(filename, "r") as f:
            state = json.load(f)
        drone = cls(state["drone_id"], state["brand"])
        # Re‑inject sensors dynamically
        for sensor_name in state["sensors"]:
            if sensor_name == "Lidar":
                drone.add_sensor(Lidar())
            elif sensor_name == "GPS":
                drone.add_sensor(GPS())
        # Battery and temperature are private, so we don’t overwrite directly
        return drone


# ---------- Example Usage ----------
if __name__ == "__main__":
    d1 = DeliveryDrone("DRN001", "SkyTech")
    d1.add_sensor(Lidar())
    d1.add_sensor(GPS())

    d1.Maps("Harare CBD")
    d1.use_sensors()
    d1.update_battery(15)

    print("Battery:", d1.battery_level)

    # Save state
    d1.serialize_state("drone_state.json")

    # Reboot from file
    d2 = DeliveryDrone.reboot("drone_state.json")
    d2.Maps("Marondera")
    d2.use_sensors()
