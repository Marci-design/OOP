# Base class for all vehicles
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")

# Subclass for cars
class Car(Vehicle):
    def move(self):
        print("Driving on the road!")

# Subclass for planes
class Plane(Vehicle):
    def move(self):
        print("Flying high in the sky! ")


# Create instances of each vehicle type
my_car = Car()
my_plane = Plane()

# Put all vehicles in a list
vehicles = [my_car, my_plane]

# Loop through the list and call the 'move' method on each object
for vehicle in vehicles:
    vehicle.move()