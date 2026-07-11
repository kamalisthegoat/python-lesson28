class BMW:
    def speed(self):
        print("BMW speed is 250 km/h")

class Ferrari:
    def speed(self):
        print("ferrari speed is 340 km/h")

b = BMW()
f = Ferrari()

for car in (b, f):
    car.speed()