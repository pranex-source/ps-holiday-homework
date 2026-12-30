"""
Given an array containing the marks of students, print all the marks greater than or equal to 40.

Input: [25, 65, 80, 35, 90, 40]

Output: [65, 80, 90, 40]

"""
ls=[25, 65, 80, 35, 90, 40]
ls1=[]
for i in ls:
    if(i>=40):
        ls1.append(i)
print(ls1)        
