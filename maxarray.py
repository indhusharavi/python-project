import array
n=int(input())
a=array.array('i')
for i in range(n):
    d=int(input())
    a.append(d)
min=a[0]
for n in a:
    if n<min:
        min=n
print(min)
