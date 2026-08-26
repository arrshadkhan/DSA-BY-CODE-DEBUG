#   Q1 Find the larget element of Array? 

# nums=[55,32,-97,99,3,67,120]
# largest_element=float('-inf')
# for i in range(len(nums)):
#     largest_element=max(largest_element,nums[i])
# print(largest_element)

#   Q2 Find the second larget element of Array?

# nums.sort() #My way
# print(f"largest element ={nums[-1]}")
# print(f"second  element ={nums[-2]}")

#   Better solution
nums=[55,32,97,-55,45,32,88,21]
# largest=float('-inf')
# for i in range(len(nums)):
#     largest=max(largest,nums[i])
# s_largest=float("-inf")
# for j in range(len(nums)):
#     if nums[j]==largest:
#         continue
#     s_largest=max(s_largest,nums[j])
# print(largest)
# print(s_largest)

#   Optimal Solution
largest=float('-inf')
s_largest=float('-inf')
for i in range(len(nums)):
    if nums[i]>largest:
        s_largest=largest
        largest=nums[i]
    elif nums[i]>s_largest and nums[i]!=largest:
        s_largest=nums[i]
print(s_largest)


# s_smallest and s_largest code
# a=[]
# n=len(a)
# largest=float('-inf')
# s_largest=float('-inf')
# for i in range(n):
#     largest=max(largest,a[i])
# for j in range(n):
#     if a[j]==largest:
#         continue
#     s_largest=max(s_largest,a[j])
# smallest=float('inf')
# for i in range(n):
#     smallest=min(smallest,a[i])
# s_smallest=float("inf")
# for j in range(n):
#     if a[j]==smallest:
#         continue
#     s_smallest=min(s_smallest,a[j])
# print(s_largest,s_smallest)