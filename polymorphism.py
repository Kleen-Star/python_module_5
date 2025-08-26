class Vehicles:
    def __init__(self):
        pass

    def move(self):
        return "Vehicle is moving..."
    

class Car():
    def move(self):
        return "Car is driving..."

class Plane():
    def move(self):
        return "plane is flying..."
    
objects = [Car(), Plane()]

for object in objects:
    print(object.move())