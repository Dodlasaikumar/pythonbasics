from abc import ABC, abstractmethod

class Device(ABC):
    @abstractmethod
    def power_on(self):
        pass
    @abstractmethod
    def power_off(self):
        pass
class SmartDevice(Device):
    def __init__(self, brand):
        self.brand = brand
    @abstractmethod
    def connect_wifi(self):
        pass
    @abstractmethod
    def device_info(self):
        pass
    def show_brand(self):
        return f"Device Brand: {self.brand}"

class Mobile(SmartDevice):
    def power_on(self):
        return "Mobile is now Powered ON."
    def power_off(self):
        return "Mobile is now Powered OFF."
    def connect_wifi(self):
        return "Mobile connected to WiFi successfully."
    def device_info(self):
        return "This is a Smart Mobile Device."
def main():
    print("=== Smart Device Application (Multi-Level Abstraction) ===")
    brand = input("Enter Mobile Brand: ")
    mobile = Mobile(brand)
    print(mobile.show_brand())
    print(mobile.power_on())
    print(mobile.connect_wifi())
    print(mobile.device_info())
    print(mobile.power_off())

if __name__ == "__main__":
    main()
