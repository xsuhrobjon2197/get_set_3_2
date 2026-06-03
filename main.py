#2-m
class Phone:
    def __init__(self, model, battery):
        self.model = model
        self.__battery = battery

    def get_battery(self):
        return self.__battery

    def set_battery(self, new_battery):
        if 0 < new_battery:
            self.__battery = new_battery
        else:
            print("Battery cannot be zero")

p1 = Phone("IPhone", 88)

print(p1.model)
print(p1.get_battery())

p1.set_battery(89)
print(p1.get_battery())

p1.set_battery(90)
print(p1.get_battery())
