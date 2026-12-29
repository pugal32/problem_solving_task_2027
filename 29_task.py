
# # Given a list of integers, print the sum of numbers between two integers a and b. Assume a < b
# # 	Input
# # 	Array = [4, 1, 4, 8, 2, 4, 10, 1]
# # 	a = 3
# # 	b = 7
	
# # 	Numbers between 3 and 7 are 4, 4, 4
# # 	Answer is 4 + 4 + 4 = 12
# # 	Output: 12 [5 marks]
# def between(arr,a,b):
#     result=0
#     for i in range(0,len(arr)):
     
#         if arr[i]>a and arr[i]<b:
#             result=result+arr[i]
#     print(result)

# arr=[4, 1, 4, 8, 2, 4, 10, 1]
# a=3
# b=7
# between(arr,a,b)
	
# # Binary search: print the number of comparisons in descending order 
def search(arr,target):
    comparisons=0
    right=len(arr)-1
    left=0
    while left <= right:
        mid=(left+right)//2
        comparisons+=1
        if arr[mid]==target:
            print(mid)
            break
        elif target > arr[mid]:
            right=mid-1
        else:
            left=mid+1
arr = [50,40,30,29,20,10]
search(arr, 40)

# You are given the Electricity Meter Reading for the N months inside a list. You need to find out the Final Bill Amount for the three months.
# For the first 100 kWh, the rate is ₹8 per kWh. 
# For the next 200 kWh (from 101 to 300 kWh), the rate is ₹12 per kWh.
# For any usage above 300 kWh, the rate is ₹15 per kWh.
# For usage = 350 kWh:
# First 100 kWh = 100 × ₹8 = ₹800
# Next 200 kWh = 200 × ₹12 = ₹2400
# Remaining 50 kWh = 50 × ₹15 = ₹750
# Total Bill = ₹800 + ₹2400 + ₹750 = 3950
# The program takes an array of usages, the program prints the sum
# example usages = [350, 150, 100];
# def eb(bill):
#     total=0
#     for i in range(0,len(bill)):
#         if bill[i]==100:
#             total=total+(100*8)
#         elif bill[i] >101 and bill[i]<300:
#             total=total+(200*12)
#         elif bill[i] >300:
#             total=total+(50*15)
#     print(total)
# bill=[350, 150, 100]
# eb(bill)

