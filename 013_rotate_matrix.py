# #   ROTATE MATRIX BY 90* 
# #       BRUTE FORCE   
# matrix = [[1,2,3],
#           [4,5,6],
#           [7,8,9]]
# r,c=len(matrix),len(matrix[0])
# print(matrix)
# # result = [[0]* c for _ in range(r)]
# # for i in range(r):
# #     for j in range(c):
# #         result[j][r-1-i]=matrix[i][j]
# # print(result)

# #   optimal solution ,TRANSPOSE THEN REVERSE
# for i in range(r):
#     for j in range(i+1,c):
#         matrix[j][i],matrix[i][j]=matrix[i][j],matrix[j][i]
# for i in range(len(matrix)):
#     matrix[i].reverse()
# print(matrix)

#   SPIRAL MATRIX  ONE & ONLY SOLTUION OPTIMAL
matrix = [[1,2,3,4],
          [10,11,12,5],
          [9,8,7,6]]
result =[]
left ,top = 0,0
right, bottom =len(matrix[0])-1,len(matrix)-1
while left<=right and top <=bottom:
    for i in range(left,right+1):
        result.append(matrix[top][i])
    top+=1
    for j in range(top,bottom+1):
        result.append(matrix[j][right])
    right-=1
    if top <=bottom:
        for k in range(right,left-1,-1):
            result.append(matrix[bottom][k])
        bottom-=1
    if left<=right:
        for l in range(bottom,top-1,-1):
            result.append(matrix[l][left])
        left+=1
print(result)