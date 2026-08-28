class Divya:
    def friend(self):
        print("Divya")
class Jezhina:
    def friend2(self):
        print("Jezhina")
class Indhusha(Divya,Jezhina):
    def weare(self):
        print("Indhusha's Best friends")
b=Indhusha()
b.friend()
b.friend2()
b.weare()
