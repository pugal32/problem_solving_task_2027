# # Given a string, write a program to count and print the total number of vowels (a, e, i, o, u) present in the string. Consider both uppercase and lowercase vowels.
# # Given a number, check if it's a prime number or not. 
# # Given an array of integers, count the number of occurrences of the maximum number

# 31 Dec
def vowels(v):
    count=0
    for i in range(0,len(v)):
        if v[i] in "aeiouAEIOU":
            count=count+1
    print(count)
vowels(v="pugal")
vowels(v="ApplEE")

  # Given a number, check if it's a prime number or not. 
def prime(n):
    count=0
    if n <=1:
        print("not a prime")
        return
    for i in range(1,n+1):
        if n%i==0  :
            count=count+1
    if count ==2 :
        print(" prime")
   
    else:
        print("not a prime")
       
prime(n=2)
    
# Given an array of integers, count the number of occurren
def mix(arr):
    count=1
    a=arr[0]
    for i in range(1,len(arr)):
        if arr[i]> a:
            a=arr[i]
            count=1
        if arr[i]==a:
            count=count+1
    print(a,count)
arr=[99,33,44,55,99,100,66,77,100,55,22,77]
mix(arr)
