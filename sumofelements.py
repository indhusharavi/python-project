import array
n=int(input())
a=array.array('i')
for i in range(n):
    d=int(input())
    a.append(d)
sum=0
for i in a:
        sum+=i
print("sum:",sum)

