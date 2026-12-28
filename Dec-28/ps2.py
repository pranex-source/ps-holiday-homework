"""
Implement Binary search and print the number of comparisons done to find the
 element. Assume you start the comparison from the middle element (5 marks).

"""
ls=[6,7,8,9,12,13]
key=7
low=0
cmp=0
high=len(ls)-1
v=-1
while(low<=high):
    mid=(low+high)//2
    cmp+=1
    if(ls[mid]==key):
        v=mid
        break
    elif(ls[mid]<key):
        low=mid+1
    elif(ls[mid]>key):
        high=mid-1
print("Position:",v)
print("Comparison:",cmp) 