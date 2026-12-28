PLAYER1=1
PLAYER2=2
DRAW=-1

def checkWinnerDraw(board,row,col,win_condition):
    count=1
    val=board[row][col]
    height=len(board)
    width=len(board[0])

    #verticala in jos
    for i in range(1,win_condition):
        if 0<=row+i<height and board[row+i][col]==val:
            count+=1
        else:
            break
    if count==win_condition:
        return val

    #orizontala
    count=0
    for i in range(-win_condition+1,win_condition):
        if count==win_condition:
            return val

        if 0<=col+i<width and board[row][col+i]==val:
            count+=1
        else:
            count=0
    if count==win_condition:
        return val

    #diag secundara
    count=0
    for i in range(-win_condition+1,win_condition):
        if count==win_condition:
            return val

        if 0<=row-i<height and 0<=col+i<width and board[row-i][col+i]==val:
            count+=1
        else:
            count=0
    if count==win_condition:
        return val

    #diag principala
    count=0
    for i in range(-win_condition+1,win_condition):
        if count==win_condition:
            return val

        if 0<=row+i<height and 0<=col+i<width and board[row+i][col+i]==val:
            count+=1
        else:
            count=0
    if count==win_condition:
        return val
    

    count=0
    for i in range (0,width):
        if (board[0][i] is None):
            count+=1
    if count==0:
        return DRAW
    return None


class Board:
    def __init__(self,width,height,win_condition):
        if width<4 or height<4:
            raise ValueError("Both width and height must be greater or equal to 4")
        elif width>12 or height>12:
            raise ValueError("Both width and height must be lower than 12")
        
        if win_condition>width and win_condition>height:
            raise ValueError("Impossible to achieve win condition")
        elif win_condition<2:
            raise ValueError("Invalid win condition, too small")
       
        self.width=width 
        self.height=height
        self.win_condition=win_condition
        self.result=None
        
        self.board=[[None for _ in range(width)] for _ in range(height)]


    def move(self, col, player):
        if self.result is not None:
            raise ValueError("Cannot make moves after the end of the game") 

        if not 0<=col<self.width:
            raise IndexError("The selected column is outside the board")

        row=None
        for i in range (self.height-1,-1,-1):
            if self.board[i][col] is None:
                row=i
                break
        if row is None:
            raise IndexError("The selected column has no free position") 
        self.board[row][col]=player
        self.result=checkWinnerDraw(self.board,row,col,self.win_condition)
        return row
    

    
        
