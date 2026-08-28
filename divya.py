n=6
for i in range(n):
    for j in range(n):
        if i==0 and j<4 or j==1 or i==5 and j<4 or j==4 and i!=0 and i!=n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
