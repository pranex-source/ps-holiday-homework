"""
Given an array of integers, count the number of occurrences of the maximum number
"""
ls=[1,7,6,4,7,7,2,3]
max=ls[0]
for i in ls:
    if(max<i):
        max=i
c=0
for j in ls:
    if(max==j):
        c+=1
print("Count max:",c)        
