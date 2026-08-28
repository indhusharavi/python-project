class Grandparents:
    def Grandma(self):
        print("Janaki")
    def Grandpa(self):
        print("Ram")
class Parents(Grandparents):
    def Mother(self):
        print("Umasankari")
    def Father(self):
        print("Ravi")
class Daughters(Grandparents):
    def firstdaughter(self):
        print("Indhusha")
    def seconddaughter(self):
        print("Kanimozhi")
class sons(Daughters):
    def son1(self):
        print("No sons")
o=Daughters()
o.Grandma()
o.Grandpa()
o=Parents()
o.Mother()
o.Father()
o=Daughters()
o.firstdaughter()
o.seconddaughter()
o=sons()
o.son1()