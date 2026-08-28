import array
n=int(input())
a=array.array('i')
for i in range(n):
    val=int(input())
    a.append(val)
t=int(input("Enter target value"))
left=0
right=n-1
result=-1
while left<=right:
    mid=(left+right)//2
    if a[mid]==t:
        result=mid
        break
    elif a[mid]<t:
        left=mid+1
    else:
        right=mid-1
if result!=-1:
    print("Element found at index:",result)
else:
    print("Element not found")