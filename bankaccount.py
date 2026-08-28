class Account:
    def __init__(self):
        self.__Bank="Indian"
        self.__Username="Indhusharavi"
        self.__Phonenumber="8015583668"
        self.__Accountpassword="***"
        self.__IFSCcode="INA234ZX890"
    def getname(self):
        print(self.__Bank)
        print(self.__Username)
        print(self.__Phonenumber)
        print(self.__Accountpassword)
        print(self.__IFSCcode)
        print(self.__Credit)
        print(self.__Debit)
ob=Account()
ob.getname()
