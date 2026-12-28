
# Find GCD between 3 numbers (5 marks)

def gcd(a,b,c):
    result=0
    if a < b and a <c:
        result=a
    elif b < a and b <c:
        result=b
    else:
        result=c
    print(result)   
    for i in range(result,0,-1):
   
        if a% i==0 and b %i==0 and c % i==0:
            print(i)
            break
       
     
        
    print(i)      

gcd(a=12,b=18,c=24)



# Implement Binary search and print the number of comparisons done to find the element. Assume you start the comparison from the middle element (5 marks).
def binary(arr,target):
    right=len(arr)-1
    left=0
    comparisons=0
    while left <=right:
        mid=(left+right)//2
        comparisons+=1
        if target==arr[mid]:
            print(comparisons,mid)
            break
        elif target < mid:
            right=mid-1
        else:
            left=mid+1

arr=[10, 20, 30, 40, 50, 60, 70]
target=60
binary(arr,target)


# You are building a cart page for your website. The website sells (10 marks)
# Mug - M - 500 INR Per piece
# Jeans - J - 3000 INR Per piece
# T shirt - T - 1500 INR Per piece
# Pen - P - 10 INR Per piece

# You need to calculate the total price of the cart based on the sample Input and output as items
# are added on the cart
# Sample Input [“M 3”, “J 1”, “T 2”]
# Output
# 7500 INR

# Explanation
# Sample Input
# The first line indicates the number of lines of the input
# The next time indicates the items and space with price
# M is Mug, J is Jeans, T is for T shirt, P is for Pen
# Sample Output
# 3 Mugs is 1500




def sample(cart):
    total=0
    for i in range(0,len(cart)):
        a=cart[i].split(" ") 
        if a[0]=="M":
            total=int(a[1])*500
        if a[0] =="J":
            total=total+int(a[1])*3000
        if a[0]=="T":
            total=total+int(a[1])*1500

    print(total)
cart = ["M 3", "J 1", "T 2"]
sample(cart)


# a=[1 ,2, 3 ,4 ,5 ,6, 8, 9 ,10]
# print(len(a),"l")
# su=0
# b=0
# for i in range(0,len(a)+2):
#     su=su+a[i]
#     print(a[i],i,"p")
#     b=b+i
    
# print(su,b)