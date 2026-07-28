# cheack wheather number is palindrome or not!
#reverse order logic
# n=1234
# result=0
# while n>0:
#     ld=n%10
#     result=(result*10)+ld
#     n=n//10
# print(result)
# print(n==result)

# result=[]
# while n>0:
#     remainder=n%10
#     result.append(remainder)
#     n=n//10
# print(result)

#Armstrong number
# num=153
# nod=len(str(num))
# result=0
# while num>0:
#     ld=num%10
#     result+=ld**nod
#     num=num//10
# print(result)

# Factors / divisors
num=40
result=[]
#Brute force
# for i in range(1,21):
#     if num%i==0:
#         result.append(i)
# print(result)
#better solution
for i in range(1,num//2+1):
    if num%i==0:
        result.append(i)
result.append(num)
print(result)
