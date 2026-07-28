# # factoril using recursion
# def fact(num,i):
#     if num==1 or num==0:
#         return 1
#     if i==1:
#         return num
#     return fact(num*i,i-1)
# num=1
# print(fact(num,num-1))

# #main method
# def fact(num):
#     if num==0 or num==1:
#         return 1
#     return num*fact(num-1)
# print(fact(6))

# Reverese subarray recursive call geekfor geeks problem
# class Solution:
# 	def reverseSubArray(self,arr,l,r):
#             l-=1
#             r-=1
#             def reverse(left,right):
#                 if left>=right:
#                     return
#                 arr[left],arr[right]=arr[right],arr[left]
#                 reverse(left+1,right-1)
#             reverse(l,r)
#             return arr
# obj=Solution()
# arr=[1,2,3,5,7,9,0,6,4]
# l=1
# r=5
# print(arr)
# print(obj.reverseSubArray(arr,l,r))

#   Using while loop
def func(arr,l,r):
    while l<=r:
        arr[l],arr[r]=arr[r],arr[l]
        l+=1
        r-=1
    return arr
arr=[1,2,3,5,7,9,0,6,4]
l=2; r=6
print(arr)
print(func(arr,l,r))