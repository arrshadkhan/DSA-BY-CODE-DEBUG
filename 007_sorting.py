# Selction sort 
#inde=0,1,2,3,4,5, 6,7 ,8, 9
# nums=[5,7,9,5,4,3,27,1,22,6]
# for i in range(len(nums)-1):
#     mid=i
#     for j in range(i+1,len(nums)):
#         if nums[j] < nums[mid]:
#             mid=j
#     nums[i],nums[mid]=nums[mid],nums[i]
# print(nums)
# #reverse
# nums=[5,7,9,5,4,3,27,1,22,6]
# for i in range(len(nums)-1):
#     mid=i
#     for j in range(i+1,len(nums)):
#         if nums[j] > nums[mid]: #for reverse just use
#             mid=j                   # > symbol
#     nums[i],nums[mid]=nums[mid],nums[i]
# print(nums)

# #   Bubble Sort
# nums=[5,8,1,6,9,2,4]
# for i in range(len(nums)-2,-1,-1):
#     for j in range(0,i+1):
#         if nums[j]>nums[j+1]:
#             nums[j],nums[j+1]=nums[j+1],nums[j]
# print(nums)
# # descending order
# nums=[5,8,1,6,9,2,4]
# for i in range(len(nums)-2,-1,-1):
#     for j in range(0,i+1):
#         if nums[j]<nums[j+1]:
#             nums[j],nums[j+1]=nums[j+1],nums[j]
# print(nums)

#   Insertion sort
# nums=[3,5,6,4,8,9,10,7,1]
# n=len(nums)
# for i in range(1,n):
#     key=nums[i]
#     j=i-1
#     while j>=0 and nums[j]>key:
#         nums[j+1]=nums[j]
#         j-=1
#     nums[j+1]=key
# print(nums)

# #   Merge sort
# arr=[3,5,6,4,8,9,10,7,1]
# print(arr)
# def merge_sort(arr):
#     if len(arr)<=1:
#         return arr
#     mid=len(arr)//2
#     left=arr[:mid]
#     right=arr[mid:]
#     left_sort=merge_sort(left)
#     right_sort=merge_sort(right)
#     return merge_arr(left_sort,right_sort)
# def merge_arr(left_sort,right_sort):
#     result=[]
#     i,j=0,0
#     n,m=len(left_sort),len(right_sort)
#     while i<n and j<m:
#         if left_sort[i]<=right_sort[j]:
#             result.append(left_sort[i])
#             i+=1
#         else:
#             result.append(right_sort[j])
#             j+=1
#     if i<n:
#         while i<n:
#             result.append(left_sort[i])
#             i+=1
#     if j<m:
#         while j<m:
#             result.append(right_sort[j])
#             j+=1
#     return result
# sorted_arr=merge_sort(arr) 
# print(sorted_arr)

#   Quick Sort
nums=[4,1,7,6,3,2,8]
print(nums)
low=0
high=len(nums)-1
def partition(nums,low,high):
    pivot=nums[low]
    i=low
    j=high
    while i<j:
        while i<=high-1 and nums[i]<=pivot:
            i+=1
        while j>=low+1 and nums[j]>pivot:
            j-=1
        if i<j:
            nums[i],nums[j]=nums[j],nums[i]
    nums[low],nums[j]=nums[j],nums[low]
    return j
def quick_sort(nums,low,high):
    if low<high:
        p_index=partition(nums,low,high)
        quick_sort(nums,low,p_index-1)
        quick_sort(nums,p_index+1,high)
quick_sort(nums,low,high)
print(nums)