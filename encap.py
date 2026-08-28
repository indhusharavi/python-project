class Account:
    def __init__(self):
        self.__bank="Indian Bank"
    def getbank(self):
        print(self.__bank)
ob=Account()
ob.getbank()