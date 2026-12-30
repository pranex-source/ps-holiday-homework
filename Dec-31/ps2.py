"""
Given two arrays, emp_names and salary, where emp_names[i] represents the name of an employee and salary[i] represents their corresponding salary, find and print the name of the employee who earns the maximum salary.

You can assume that both arrays have the same length.

Sample Input 1:
emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]
Sample Output 1:
Sneha
Explanation: Sneha earns the maximum salary of 50,000.

ample Input 2:
emp_names = ["Kiran", "Meena", "John", "Divya", "Sam"]
salary = [60000, 85000, 75000, 90000, 50000]

Sample Output 2:
Divya
Explanation: Divya earns the maximum salary of 90,000, which is the highest among all employees.

"""
emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]
max=salary[0]
c=0
for i in range(len(salary)):
    if(max<salary[i]):
        max=salary[i]
        c=i
print(emp_names[c])        
