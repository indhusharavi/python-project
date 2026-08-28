class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Linkedlist:
    def __init__(self):
        self.head=None
    def insertbegin(self,x):
        newnode=Node(x)
        newnode.next=self.head
        self.head=newnode
    def printlist(self):
        curr=self.head
        while curr!=None:
            print(curr.data,end=" ")
            curr=curr.next
        print()                                                                                                                                                                                                                                                                                                                                                                                                                                                      
n=int(input("Enter size of the linked list:"))
l=Linkedlist()
for i in range(n):
    x=int(input())
    l.insertbegin(x)
l.printlist()

