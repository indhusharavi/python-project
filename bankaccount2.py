class Bank:
    def __init__(self):
        self.__Balance=1000000
        self.__deposit=9999999
        self.__withdraw=1
    def getall(self):
        print(self.__Balance)
        print(self.__deposit)
        print(self.__withdraw)
        print("total balance=",self.__Balance+self.__deposit-self.__withdraw)
ob=Bank()
ob.getall()