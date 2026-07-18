class car:
    brand = ''
    model = ''
    def __init__(self,b,m):
        self.brand = b

        self.model = m


    def start(self):
        print("The car has started")

    def stop(self):
        print("The car has stopped")


class electric_car(car):
    battery_capacity = ''
    def charge(self):
        print("The battery of the car is charged") 


car1 = car('Bugatti','Veron')
car1.start()

car2 = electric_car("Lamborghini","Hurracane")
car2.start()
car2.charge()
