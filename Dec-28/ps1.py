"""
Find GCD between 3 numbers (5 marks)
"""
a=int(input())
b=int(input())
c=int(input())
while(a%b!=0):
    c=a%b
    a=b
    b=c
a=b
b=c
while(a%b!=0):
    c=a%b
    a=b
    b=c
print(b)    
    