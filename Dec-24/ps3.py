"""

Given an array of strings, find the string that comes first alphabetically without using any library functions. 

"""
ls=["orange","apple","banana","abc"]
min=ls[0]
for i in ls:
    if(min>i):
        min=i
print(min)        