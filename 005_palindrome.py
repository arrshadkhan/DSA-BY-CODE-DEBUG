# nums=232
# x=nums
# result=0
# while x>0:
#     ld=x%10
#     result=(result*10)+ld
#     x=x//10
# print(nums==result)

#   String
# sentance='mom'
# x=sentance[::-1]
# print(x==sentance)


string='nitin'
l=0
r=len(string)-1
# while l<=r:
#     if string[l]!=string[r]:
#         print(False)
#         break
#     l+=1
#     r-=1
# else:
#     print(True)

def palin(string,l,r):
    if string[l]!=string[r]:
        return False
    if l>=r:
        return True
    return palin(string,l+1,r-1)
print(palin(string,l,r))