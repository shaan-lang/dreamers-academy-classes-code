class vehicle:

    def __init__(self,brand,model,speed):

        self.brand = brand
        self.model = model
        self.speed = speed

class car(vehicle):

    

    def __init__(self,brand,model,speed,distance):

        self.distance = distance
        

        super().__init__(brand,model,speed)

    def time(self,speed):

        return self.distance/self.speed

class bike(vehicle):

    

    def __init__(self,brand,model,speed,distance):

        self.distance = distance
       

        super().__init__(brand,model,speed)

    def time(self,speed):

       return  self.distance/self.speed


vehicle_speed = int(input("Enter your vehicle speed in km/h:"))


car1 = car("Lamborghini","Hurracane",vehicle_speed,200)




print(f"time of car :{round(car1.time(vehicle_speed))}")
bike1 = bike("Kawasaki","Zx10r",vehicle_speed,100)



print(f"time of bike:{round(bike1.time(vehicle_speed))}")
        



        

    




