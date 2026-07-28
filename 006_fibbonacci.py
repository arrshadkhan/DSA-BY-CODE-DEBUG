#basic approach best overall O(n)s(1)
# def fib(n):
#     if n<=1:
#         print(n)
#     a=0
#     b=1
#     print(a)
#     print(b)
#     for _ in range(2,n):
#         c=a+b
#         a=b
#         b=c
#         print(c)
# print(fib(10))

#Aleternative
# def fib(n):
#     if n<=1:
#         return n
#     a=0
#     b=1
#     for _ in range(2,n-1):
#         a,b=b,a+b
#     return b

#recursive O(2^n)
# def fib(n):
#     if n==0 or n==1:
#         return n
#     return fib(n-1)+fib(n-2)

#good for not repeat call
memo={}  #O(n)S(n)
def fib(n):
    if n in memo:
        return memo[n]
    if n==0 or n==1:
        return n
    memo[n]=fib(n-1)+fib(n-2)
    return memo[n]
print(fib(6) )

