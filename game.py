from board import Board
from player import Player

class Game:

    def __init__(self,player1:str,player2:str) -> None:
        self.board = Board()
        #if two same name person comes
        if player1==player2:
            player2 = f'{player1} 2'
        self.player1 = Player(player1,"O")
        self.player2 = Player(player2,"X")

    def take_valid_position_input(self, player: Player):
            self.board.display_board()
            position = player.get_move()

            #duplicate position selection check
            while not self.board.update_cell(position, player.symbol):
                print("Invalid Move")
                self.board.display_board()
                print("Enter Valid Move")
                position = player.get_move()
            self.board.display_board()

    
    def run_game(self):
        self.board.instruction_board_positions()
        while True:
            #Player 1
            self.take_valid_position_input(self.player1)
            if self.board.check_winner(self.player1.symbol):
                print(f'{self.player1.name} ({self.player1.symbol}) Win')
                break

            #Draw Check
            if self.board.is_full():
                self.board.display_board()
                print("Match Draw")
                break

            #Player 2
            self.take_valid_position_input(self.player2)
            if self.board.check_winner("X"):
                print(f'{self.player2.name} ({self.player2.symbol}) Win')
                break

             #Draw Checks
            if self.board.is_full():
                print("Match Draw")
                break






    
