#   2d list / matrix

# matrix = [[5,20,3],[7,-10,9],[1,-52,6]]
# # row = len(matrix)
# # col = len(matrix[0])
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         print(matrix[row][col],end=' ')
#     print('')
# print(10*'=')

#   print upper diagonal
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         if col>=row:
#             print(matrix[row][col],end=' ')
#         else:
#             print('*',end=' ')
#     print('')
# print('\n')

#   print lower triangle 
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         if col<=row:
#             print(matrix[row][col],end=' ')
#         else:
#             print('*',end=' ')
#     print('') 
# print('\n')

#   print diagonal right
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         if col==row:
#             print(matrix[row][col],end=' ')
#         else:
#             print('*',end=' ')
#     print('') 
#   diagonal left
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         if col + row == 2:
#             print(matrix[row][col],end=' ')
#         else:
#             print('*',end=' ')
#     print('') 

#       TRANSPOSE OF MATRIX
# row=len(matrix)
# col = len(matrix)
# result = [[0]*row for _ in range(col)]
# for i in range(col):
#     for j in range(row):
#         result[j][i]=matrix[i][j]
# print(result)
#   WITHOUT CREATING EXTRA SPACE
# for i in range(row):
#     for j in range(i+1,col):
#         matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
# print(matrix)

#   PRINT MATRIX ROW AND COL ZERO IF IN TAHT COL ZERO ELEMENT HAS.
'''   EXAMPLE  1 0 1   TO    0 0 0
               1 5 7         1 0 7       '''
#   BRUTE FORCE
# matrix = [[1,1,1],[1,0,1],[1,1,1]]
# def make_zero(matrix,row,col):
#     r , c = len(matrix),len(matrix[0])
#     for i in range(r):
#         if matrix[i][col] != 0:
#             matrix[i][col]=float('inf')
#     for j in range(c):
#         if matrix[row][j] != 0:
#             matrix[row][j]=float('inf')
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         if matrix[row][col]==0:
#             make_zero(matrix,row,col)

# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         if matrix[row][col]==float('inf'):
#             matrix[row][col]=0
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         print(matrix[row][col],end=" ")
#     print("")

#   OPTIMAL SOLUTION

# h_row = [0 for _ in range(len(matrix))]
# h_col = [0 for _ in range(len(matrix[0]))]
# print(h_row,h_col)
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         if matrix[row][col] == 0:
#             h_row[row] = float('inf')
#             h_col[col] = float('inf')
# for row in range(len(matrix)):
#     for col in range(len(matrix[0])):
#         if h_row[row] or h_col[col] == float('inf'):
#             matrix[row][col] = 0
# print(matrix)