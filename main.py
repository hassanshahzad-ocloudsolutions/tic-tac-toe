from game import Game

class Main:

    def start(self):
        p1 = str(input("Enter Player 1 Name: ")).capitalize()
        p2 = str(input("Enter Player 2 Name: ")).capitalize()
        game = Game(p1,p2)
        game.run_game()

if __name__== "__main__":
    
    obj = Main()
    obj.start()