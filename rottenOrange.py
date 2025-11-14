def rotten_oranges(matrix):
    n = len(matrix)
    m = len(matrix[0])
    vector = []
    time = 0
    one_count = 0
    drow = [-1,0,1,0]
    dcol = [0,1,0,-1]
    for i in range(0,n):
            for j in range(0,m):
                if matrix[i][j] == 2:
                    vector.append((i,j,0))
                if matrix[i][j] == 1:
                    one_count += 1

    while len(vector) != 0: 
        node = vector.pop(0) #pops the first element bu inefficient
        row = node[0]
        col = node[1]
        time = node[2]
        for i in range(0,4):
            nrow = row + drow[i]
            ncol = col + dcol[i]
            if nrow >= 0 and nrow < n and ncol >= 0 and ncol < m and matrix[nrow][ncol] == 1 :
                vector.append((nrow,ncol,time + 1))
                matrix[nrow][ncol] = 2
                one_count -= 1
    if  one_count > 0:
        return -1
    else:
        return time
    
# Example 1
mat1 = [
    [0,1,2],
    [0,1,2],
    [2,1,1]
]
print(rotten_oranges(mat1))  # Expected: 1

# Example 2
mat2 = [[2,2,0,1]]
print(rotten_oranges(mat2))  # Expected: -1

# Example 3
mat3 = [
    [2,2,2],
    [0,2,0]
]
print(rotten_oranges(mat3))  # Expected: 0

# Another custom case
mat4 = [
    [2,1,1],
    [1,1,0],
    [0,1,1]
]
# This is the classic LeetCode example: expected 4
print(rotten_oranges(mat4))

        

        


