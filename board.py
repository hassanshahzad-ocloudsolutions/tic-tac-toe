
class Board:

    def __init__(self) -> None:
        self.grid = [[" ", " ", " "], 
            [" "," "," "],
            [" "," "," "]]
        
    def instruction_board_positions(self)->None:
        instruction_board = [[1,2,3], 
                             [4,5,6],
                             [7,8,9]]

        print("\nInstruction Board\n")
        for i in range(3):
            for j in range(3):
                print(instruction_board[i][j], end=" | " if j < 2 else "")
            print("\n") 
            if i < 2:
                print("---------")

    def display_board(self)->None:
        print("\nCurrent Board\n")
        for i in range(3):
            print(" | ".join(self.grid[i]))
            if i < 2:
                print("-" * 9)
        print("\n")
    
    def is_full(self)->bool:
        for row in self.grid:
            if " " in row:
                return False
        return True
    
    def update_cell(self,position:int, symbol:str)->bool:
        match position:
            case 1:
                if self.grid[0][0]==" ":
                    self.grid[0][0]=symbol
                else:
                    return False

            case 2:
                if self.grid[0][1]==" ":
                    self.grid[0][1]=symbol
                
                else:
                   return False

            case 3:
                if self.grid[0][2]==" ":
                    self.grid[0][2]=symbol
                else:
                    return False

            case 4:
                if self.grid[1][0]==" ":
                    self.grid[1][0]=symbol
                else:
                   return False
            
            case 5:
                if self.grid[1][1]==" ":
                    self.grid[1][1]=symbol
                else:
                    return False
            
            case 6:
                if self.grid[1][2]==" ":
                    self.grid[1][2]=symbol
                else:
                   return False
            
            case 7:
                if self.grid[2][0]==" ":
                    self.grid[2][0]=symbol
                else:
                   return False
            
            case 8:
                if self.grid[2][1]==" ":
                    self.grid[2][1]=symbol
                else:
                    return False
            
            case 9:
                if self.grid[2][2]==" ":
                    self.grid[2][2]=symbol
                else:
                    return False
        return True
        
    def check_winner(self,symbol: str)->bool:
        filled_row1 = (self.grid[0][0]==symbol and self.grid[0][1]==symbol and self.grid[0][2]==symbol)
        filled_row2 = (self.grid[1][0]==symbol and self.grid[1][1]==symbol and self.grid[1][2]==symbol)
        filled_row3 = (self.grid[2][0]==symbol and self.grid[2][1]==symbol and self.grid[2][2]==symbol)
        filled_col1 = (self.grid[0][0]==symbol and self.grid[1][0]==symbol and self.grid[2][0]==symbol)
        filled_col2 = (self.grid[0][1]==symbol and self.grid[1][1]==symbol and self.grid[2][1]==symbol)
        filled_col3 = (self.grid[0][2]==symbol and self.grid[1][2]==symbol and self.grid[2][2]==symbol)
        filled_digonal1 = (self.grid[0][0]==symbol and self.grid[1][1]==symbol and self.grid[2][2]==symbol)
        filled_diagonal2 = (self.grid[0][2]==symbol and self.grid[1][1]==symbol and self.grid[2][0]==symbol)
        
        any_row_filled = filled_row1 or filled_row2 or filled_row3
        any_col_filled = filled_col1 or filled_col2 or filled_col3
        any_diagonal_filled = filled_digonal1 or filled_diagonal2

        if any_row_filled or any_col_filled or any_diagonal_filled:
            return True
        
        return False
        





    
