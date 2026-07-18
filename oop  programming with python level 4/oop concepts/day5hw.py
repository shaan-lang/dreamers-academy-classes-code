from abc import ABC,abstractmethod

class Appliance(ABC):
    @abstractmethod
    def power_usage(self):
        pass

class Fan(Appliance):
    def power_usage(self,time):
        return 75*time
    
class Fridge(Appliance):
    def power_usage(self,time):
        return 200*time
        

fan_usage = int(input("How much hours have you used fan:"))

fridge_usage = int(input("How much hours have you used fridge:"))

fan = Fan()
fridge = Fridge()

print(f"TOTAL POWER USED BY FAN:{fan.power_usage(fan_usage)} watt")
print(f"TOTAL POWER USED BY FRIDGE:{fridge.power_usage(fridge_usage)} watt")

print(f"TOTAL POWER USAGE:{fan.power_usage(fan_usage)+fridge.power_usage(fridge_usage)} watt")

