# evel 3:
# Find the second maximum in an array of integers assume all elements are unique and no element is repeated again
# . 

def sample(arr):
    count=0
    max=0
    second=0
    for i in range(0,len(arr)):
        if arr[i]>max:
            second=max
            max=arr[i]

        elif second <arr[i] <max:
            second=arr[i]
    print(second)


sample([50, 20, 30, 10])
    
    

# Given two arrays, emp_names and salary, where emp_names[i] represents the name of an employee and salary[i] represents their corresponding salary, find and print the name of the employee who earns the maximum salary.

# You can assume that both arrays have the same length.

# Sample Input 1:
# emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
# salary = [25000, 45000, 30000, 50000]
# Sample Output 1:
# Sneha
# Explanation: Sneha earns the maximum salary of 50,000.

# ample Input 2:
# emp_names = ["Kiran", "Meena", "John", "Divya", "Sam"]
# salary = [60000, 85000, 75000, 90000, 50000]

# Sample Output 2:
# Divya
# Explanation: Divya earns the maximum salary of 90,000, which is the highest among all employees.

def employ(name_1,salary):
    a=salary[0]
    z=0
    for i in range(1,len(salary),+1):
        if salary[i] > a:
            a=salary[i]
            z=i
    print(name_1[z])

name_1 = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]
name_1= ["Kiran", "Meena", "John", "Divya", "Sam"]
salary = [60000, 85000, 75000, 90000, 50000]
employ(name_1,salary)

# Given an array containing the marks of students, print all the marks greater than or equal to 40.
def sample(marks):
    a=[ ]
    for i in range(0,len(marks),+1):
        if marks[i] >40 or marks[i]==40:
            a.append(marks[i])
    print(a)

marks=[25, 65, 80, 35, 90, 40]
sample(marks)
# Output: [65, 80, 90, 40]

