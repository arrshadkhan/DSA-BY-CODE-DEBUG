#   Brute Force
number =[1,2,5,7,8,9,3,6,8,9,23,64,75,34] #[1,99,101,98,2,5,3,100]
# maxi=0
# for i in range(len(number)):
#     num = number[i]
#     count=1
#     while num+1 in number:
#         count+=1
#         num+=1
#     maxi = max(count, maxi)
# print('Longest consecutive sequence: ',maxi)

#   Better Solution
# number.sort()
# maxi=0
# smallest=float('-inf')
# count=0
# for i in range(len(number)):
#     if number[i]-1==smallest:
#         count+=1
#         smallest=number[i]
#     elif number[i]-1 != smallest:
#         count=1
#         smallest = number[i]
#     maxi = max(count,maxi)
# print("Longest consecutive seq by better solution: ",maxi)
    
#   Optimal solution
nums_set = set(number)
maxi=0
for num in nums_set:
    if num-1 not in nums_set:
        count=1
        x=num
        while x+1 in nums_set:
            count += 1
            x += 1
        maxi=max(count,maxi)
print('longest consecutive seq:- ',maxi)