class Car:
    def __init__(self,no_of_wheels,no_of_airbags,no_of_seats):
       self.no_of_wheels=no_of_wheels
       self.no_of_airbags=no_of_airbags
       self.no_of_seats=no_of_seats
    def milage(self):
        print("Better")
    def speed(self):
        print("High")
BMW=Car(4,5,6)
BMW.speed()
rollsroyce=Car(4,5,6)
rollsroyce.milage()