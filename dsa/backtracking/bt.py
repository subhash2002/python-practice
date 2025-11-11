def check(board,row,col,N):
    i=col
    while i>=0:
        if board[row][i]==1:
            return False
        i-=1
        
    i,j=col,row
    while i>=0 and j>=0:
        if board[j][i]==1:
            return False
        j-=1
        i-=1
        
    i,j=col,row
    while i>=0 and j>=N:
        if board[j][i]==1:
            return False
        j+=1
        i-=1
    return True
        
        
def solve(board,col,N):
    if col>=N:
        return True
    
    for row in range(N):
        if check(board,row,col,N):
            board[row][col]=1
            
            if solve(board,col+1,N):
                return True
            
            board[row][col]=0
            
    return False
         
        
        
        
        
    
N=4
board=[[0 for i in range(N)] for j in range(N)]
solve(board,0,N)
print(board)

