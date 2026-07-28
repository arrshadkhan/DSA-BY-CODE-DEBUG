# def greet(count):
#     if count == 4:
#         return
#     print("Mr. Ratan Tata")
#     count+=1
#     greet(count)
# count=0
# print(greet(count))

#Recusion Using parameter
# def func(x,num):
#     if num == 0:
#         return
#     print(x)
#     num-=1
#     func(x,num)
# print(func("Hello",4))


# def func(num):
#     if num ==1:
#         return
#     num-=1
#     func(num)
#     print(num)
# print(func(6))
#Another method
# def func(num,count):
#     if num>=count+1:
#         return 
#     print(num)
#     num+=1
#     func(num,count)
# print(func(1,5))


#   one to 10 sum
# def func(sum_v,i,n):
#     if i > n:
#         print(sum_v)
#         return 
#     func(sum_v+i,i+1,n)
# print(func(0,1,10))
#   Easiest way***************
# def func(N):
#     if N==1:
#         return 1
#     return N+func(N-1)
# print(func(10))
def func(N):
    if N==1:
        return 1
    return N*func(N-1)
print(func(7))
