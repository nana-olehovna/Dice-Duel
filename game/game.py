from datetime import datetime

from .models import Player, Computer
from .exceptions import InvalidRollError
from .settings import GAME_LEVELS, GAME_LEVELS_CONVERT, GAME_LEVEL_OPTIONS
from .score import ScoreManager
from .utils import ValidateInputMixin, Round_Counter


class GameManager:
    def __init__(self):
        self.player = None
        self.bot = Computer()
        self.round_counts = 0
        self.round_number = Round_Counter()

    def get_name(self):
        name = input('Enter your name: ')
        return name

    def create_player(self, name):
        self.player = Player(name)

    def convert_lvl(self, game_lvl):
        if not game_lvl in GAME_LEVELS:
            return None
        rounds_count = GAME_LEVELS[game_lvl]
        lvl_name = GAME_LEVELS_CONVERT[rounds_count]
        return rounds_count, lvl_name


    def show_lvl_info(self, rounds_count, lvl_name):
        print(f"You chose {lvl_name} level, you will play {rounds_count} rounds. Good luck!")


    # intro function: creates and returns player and returns game level data

    def intro(self):
        name = self.get_name()
        player = self.create_player(name)
        while True:
            get_lvl = ValidateInputMixin()
            game_lvl = get_lvl.validate_input(GAME_LEVEL_OPTIONS)
            if game_lvl is None:
                print('Something went wrong. Please try again.')
                continue
            self.rounds_count, lvl_name = self.convert_lvl(game_lvl)
            self.show_lvl_info(self.rounds_count, lvl_name)
            break


    #       GAME PROCESS

    #definition and validation of moves

    def roll_is_valid(self):
        while True:
            try:
                move_input = input('Roll the cube: (Press "Enter")')
                if move_input.strip() != "":
                    raise InvalidRollError('Error: move was not make. Try again')
                return
            except InvalidRollError as e:
                print(e)


    def player_moves(self):
        self.roll_is_valid()
        player_round_score = self.player.roll()
        print(f"You scored {player_round_score}")
        return player_round_score


    def bot_moves(self):
        bot_round_score = self.bot.roll()
        print(f"Computer scored {bot_round_score}")
        return bot_round_score


    #saving date and time of game
    def fetch_date(self):
        date = datetime.now()
        return date.strftime("%Y-%m-%d %H:%M:%S")


    #definig round and game scenario

    def play_round(self):
        while True:
            print(f"Round {self.round_number._value} started")
            player_round_score = self.player_moves()
            bot_round_score = self.bot_moves()
            round_score = ScoreManager.count_round_score (player_round_score, bot_round_score)
            if round_score == 0:
                print("Oops... Can't be equal. Always must be a winner. Play the same round again!")
                continue
            return round_score


    def play_rounds_loop(self):
        while self.round_number._value <= self.rounds_count:
            round_score = self.play_round()

            score_mng = ScoreManager()
            score_mng.save_score(self.player, round_score)
            print(f'''Round {self.round_number._value} finished
    ----------------------------------''')
            self.round_number.increase_round_number()


    def valuate_game_result(self):
        if self.player._score > 0:
            print("You are the WINNER!")
        elif self.player._score == 0:
            print("It's a draw. I offer you play again, just for clarity)))")
        else:
            print("Sorry. You lost this game")


    def play_game(self):
        self.intro()

        self.play_rounds_loop()
        print(f"{self.player.name}'s final score of the game is {self.player._score}")
        self.valuate_game_result()
        date = self.fetch_date()
        return date, self.player, self.rounds_count
