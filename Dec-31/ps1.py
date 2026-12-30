"""
Find the second maximum in an array of integers 
assume all elements are unique and no element is repeated again.
"""
ls=[1,3,4,5,99,100,222]
max=ls[0]
for i in ls:
    if(max<i):
        max=i
max1=ls[0]
for i in ls:
    if(max>i and max1<i):
        max1=i
print(max1)        
