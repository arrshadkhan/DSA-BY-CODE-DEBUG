# Brute Force
# nums=[2,4,4,2,3,3,1,4,4,6,7,8,6,5,3,2,6,8,9,0,7]
# mums=[1,4,6,8,9,8,6,5,4,3,3,2,1,5]
# for i in range(len(mums)):
#     count=0
#     for j in range(len(nums)):
#         if mums[i] == nums[j]:
#             count+=1
#     print(f'{mums[i]}={count}')
        
# Optimal
# n=[5,3,2,2,1,5,5,7,5,10]
# m=[10,111,1,9,5,67,2]
# hash_list=[0]*11
# for num in range(len(n)):
#     hash_list[n[num]]+=1
# print(hash_list)
# for mum in range(len(m)):
#     if m[mum]<1 or m[mum]>10:
#         print(0)
#     else:
#         print(hash_list[m[mum]])

#using dict
# n=[5,3,2,2,1,5,5,7,5,10]
# m=[10,111,1,9,5,67,2]
# freq_map={}
# for i in n:
#     if i not in freq_map:
#         freq_map[i]=1
#     elif i in freq_map:
#         freq_map[i]+=1
# print(freq_map)
# for j in m:
#     if j not in freq_map:
#         print(0)
#     elif j in freq_map:
#         print(freq_map[j])

#character hashing using dict
# s='azyxyyzaaaa'
# q=['d','a','y','x']
# freq_map={}
# for i in s:
#     if i not in freq_map:
#         freq_map[i]=1
#     elif i in freq_map:
#         freq_map[i]+=1
# for j in q:
#     if j not in freq_map:
#         print(0)
#     else:
#         print(freq_map[j])

#character hashing using hashing
s='azyxyyzaaaa'  #97 to 122 ascii
q=['d','a','y','x']
hash_list=[0]*27
for i in s:
    ascii_value=ord(i)
    index=ascii_value-97
    hash_list[index]+=1
print(hash_list)
for ch in q:
    ascii_value=ord(ch)
    index=ascii_value-97
    print(f"{ch} = {hash_list[index]}")