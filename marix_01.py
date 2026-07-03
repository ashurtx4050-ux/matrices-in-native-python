#taking input from user 
# rows= int(input("enter the rows of matrix \n "))
# collum= int(input("enter the collum of matrix \n "))

# matrix=[]

# for _ in range (rows):

#     rows_input=input(f"rows {_+1}").split()

#     if len (rows_input != collum):
#         print(f" warning : you have entered {rows_input} number but matrix has {collum} collums")

#         row=[int(num) for num in rows_input]

#         matrix.append(row)

# print(" \n your matrix is :")
# for row in matrix:
#     print (row)

a=[[1,4,5],[7,8,3],[0,0,8]]
b=[[8,6,4],[7,7,4],[3,5,1]]

def multiply_matrices(a, b):

    if len(a[0]) != len (b):
        raise ValueError ("no of colum in A must be equal in B")

    result = [[0 for _ in range(len(b[0]))] for _ in range(len(a))]

    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] += a[i][k]*b[k][j]
    return result

result = multiply_matrices(a, b)
for m in result:
    print (m)
