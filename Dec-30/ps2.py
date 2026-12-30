"""
Given a number, check if it's a prime number or not. 
"""
n=int(input())
r=0
for i in range(1,n+1):
    if(n%i==0):
        r+=1
if(r==2):
    print(n,"is prime")
else:
    print(n,"isn't prime")            