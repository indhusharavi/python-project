class Stay:
    def city(self):
        print("walajabad")
        print("Guduvancheri")
class Home(Stay):
    def facility(self):
        print("All needed facility")
    def freedom(self):
        print("Full freedom in our home")
class Hostal(Stay):
    def foodfacility(self):
        print("Average food facility")
    def freedom2(self):
        print("No freedom in hostal")
ob=Hostal()
ob.city()
ob=Home()
ob.facility()
ob.freedom()
ob=Hostal()
ob.foodfacility()
ob.freedom2()
