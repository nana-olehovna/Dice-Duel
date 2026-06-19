from game.game import GameManager
from game.score import ScoreManager
from game.utils import ValidateInputMixin
from game.settings import MAIN_MENU_OPTIONS


#    Main game scenario
def game_scenario():
    game = GameManager()
    date, player, rounds_count = game.play_game()

    scores = ScoreManager()
    scores.save_results(date, player, rounds_count)


#    App
def app():
    print("Hi, this is a simple way to find out how lucky you are")
    options = ValidateInputMixin()
    scores = ScoreManager()

    while True:
        valid_option = options.validate_input(MAIN_MENU_OPTIONS)
        if valid_option == 1:
            game_scenario()
        elif valid_option == 2: 
            scores.get_results()
        else:
            print("Already leaving? Hope, you will have a better luck today! See you.")
            break


#RUN THE CODE
if __name__ == "__main__":
    app()






