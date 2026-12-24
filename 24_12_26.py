# Implement Binary search and print the number of comparisons done to find the element. Assume you start the comparison from the middle element. (10 Marks)

def sample(arr,target):
    left=0
    right=len(arr)-1
    comparisons=0
    while left <=right:
        mid=(left+right)//2
        comparisons=comparisons+1
        if arr[mid] == target:
            print(mid,comparisons)
            break
        elif target > arr[mid]:
            left=mid+1
        else:
            right=mid-1
arr = [10, 20, 30, 40, 50, 60, 70]
sample(arr, 60)

# Given an array of years, print all the years that are leap years. 
# A year is a leap year if it meets either of these conditions 
# Divisible by 400: Any year that can be divided evenly by 400 is a leap year (for example, 1600 and 2000).
# Divisible by 4 and not by 100: Any year that is divisible by 4, as long as it is not divisible by 100, is a leap year (for example, 2004 or 2024). [1, 2, 3]
# Quick Examples
# 2000: Leap year (divisible by 400)
# 2004: Leap year (divisible by 4, not by 100)
# 1900: Not a leap year (divisible by 100, but not by 400)
# 2023: Not a leap year (not divisible by 4)

def year(arr_year):
    for i in range(0,len(arr_year)):
        if arr[i] % 400==0 or arr[i] % 4==0 and arr[i] %100 !=0:
            print(arr_year[i])
arr_year = [1600, 1900, 2000, 2004, 2023, 2024]
year(arr_year)


# Given an array of strings, find the string that comes first alphabetically without using any library functions. 
def container(word):
    if len(word)==0:
        print("not value")
    else:
        a=word[0]
        for i in range(1,len(word)):
            if word[i] < a:
                a=word[i]
        print(a)
word = ["banana", "apple", "cherry", "apricot"]
container(word)


echo "# problem_solving_task_2027" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/pugal32/problem_solving_task_2027.git
git push -u origin main
git add .
git commit -m "first commit"
git push -u origin main
