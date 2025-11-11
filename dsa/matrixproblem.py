matrix=[]

for i in range(3):
    l=[]
    for j in range(3):
        val=int(input(f'enter value of {i}{j}:'))
        l.append(val)
    matrix.append(l)
print(matrix)

for row in matrix:
    print(" ".join(map(str, row)))

print(len(matrix))
altered_matrix=[]
for oi in range(len(matrix)):
    l=[]
    for ii in range(len(matrix)-1,-1,-1):
        l.append(matrix[ii][oi])
    altered_matrix.append(l)
print(altered_matrix)
                      
        
