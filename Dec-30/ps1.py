"""
Given a string, write a program to count and print the total number of vowels (a, e, i, o, u) present in the string. 
Consider both uppercase and lowercase vowels.
"""
n=input()
count=0
for j in range(len(n)):
    if(n[j]=='a' or n[j]=='e' or n[j]=='i' or n[j]=='o' or n[j]=='u' or n[j]=='A' or n[j]=='E' or n[j]=='I' or n[j]=='O' or n[j]=='U'):
        count+=1
print(count)        

