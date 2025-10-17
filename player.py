from board import Board

class Player:

    def __init__(self,name,symbol) -> None:
        self.name = name
        self.symbol =symbol
    
    #from Game class
    def get_move(self)->int:
        while True:
            try:
                position = int(input(f'{self.name}, select position (1-9): '))
    
                if position in range(1, 10):
                    return position 
                else:
                    print("Invalid position! Please select a number between 1 and 9.")
            
            except ValueError:
                # If conversion fails (e.g., user types letters)
                print("Invalid input! Please enter a number between 1 and 9.")


        