
class Chip:

    def __init__(self, total=1000):
        self.total = total  # This can be set to a default value or supplied by a user input
        self.bet = 0
        self.insurance_taken = False

    def win_bet(self):
        self.total += self.bet*2
        self.bet = 0  # reset bet to 0 after winning

    def lose_bet(self):
        self.bet = 0  # bet is already subtracted from total when placed
