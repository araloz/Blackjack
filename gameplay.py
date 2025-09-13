from .chip import Chip
from .deck import Deck
from .hand import Hand


def take_bet(self):
        if self.total <= 0:
            return print("Sorry, you do not have enough chips to bet. You are out of the game!")

        while True:
            try:
                self.bet = int(input("How many chips would you like to bet? "))
            except ValueError:
                print("Sorry, a bet must be an integer!")
            else:
                if self.bet > self.total:
                    print("Sorry, your bet can't exceed", self.total)
                else:
                    self.total -= self.bet
                    break
        return print(f"You bet {self.bet} chips.")

def hit(deck, hand):
    hand.add_card(deck.deal())
    hand.adjust_for_ace()

def double(self):
    if self.total < self.bet :
        return print("Sorry, you do not have enough chips to double down.")
    else:
        self.total -= self.bet
        self.bet *= 2
        return print(f"You doubled your bet to {self.bet} chips.")
    
def insurance(self):
    half = self.bet // 2
    if self.total < half:
        return print("Sorry, you do not have enough chips for insurance.")
    else:
        self.total -= half
        self.insurance_taken = True
        return print(f"You placed an insurance bet of {half} chips.")
    
def player_turn(deck, hand, chips):
    while True:
        choice = input("Would you like to Hit, Stand or Double Down? Enter 'h', 's' or 'd'").strip()
        if choice[0].lower() == 'h':
            hand.add_card(deck.deal())
            hand.adjust_for_ace()
            print("\nPlayer's Hand:", *hand.cards, sep='\n ')
            print("Player's Hand Value:", hand.value)
            if hand.value > 21:
                print("Player busts! Over 21.")
                player_busts(chips)
                return False
        elif choice[0].lower() == 'd':
            double(chips)
            hand.add_card(deck.deal())
            hand.adjust_for_ace()
            print("\nPlayer's Hand:", *hand.cards, sep='\n ')
            print("Player's Hand Value:", hand.value)
            if hand.value > 21:
                print("Player busts! Over 21.")
                player_busts(chips)
                return False
            return True
        elif choice[0].lower() == 's':
            print("Player stands. Dealer's turn.")
            return True
        else:
            print("Sorry, I did not understand that. Please enter 'h', 's' or 'd'.")
            continue

def dealer_turn(deck, hand):
    while hand.value < 17:
        hand.add_card(deck.deal())
        hand.adjust_for_ace()
    if hand.value > 21:
        print("Dealer busts! Over 21.")
        return hand.value
    else:
        print("Dealer stands.")
        return hand.value
    
def settle_insurance(dealer_hand, chips):
    # Does the dealer have a blackjack with the first two cards?
    if dealer_hand.value == 21 and len(dealer_hand.cards) == 2:
        if chips.insurance_taken:
            chips.total += int(chips.bet / 2) * 2  # Pay insurance 2:1
            dealer_wins(chips)
            print("Dealer has blackjack! Insurance pays out 2:1.")
        return True  # round ends (normally player loses main bet)
    else:
        if chips.insurance_taken:
            print("Dealer does not have blackjack. Insurance bet is lost.")
        return False

def show_some(player, dealer):
    print("\nDealer's Hand:")
    print(" <card hidden>")
    print('', dealer.cards[1])
    print("\nPlayer's Hand:", *player.cards, sep='\n ')
    print("Player's Hand Value:", player.value)

def show_all(player, dealer):
    print("\nDealer's Hand:", *dealer.cards, sep='\n ')
    print("Dealer's Hand Value:", dealer.value)
    print("\nPlayer's Hand:", *player.cards, sep='\n ')
    print("Player's Hand Value:", player.value)

def player_busts(chips):
    print("Player busts!")
    chips.lose_bet()

def player_wins(chips):
    print("Player wins!")
    chips.win_bet()

def dealer_busts(chips):
    print("Dealer busts!")
    chips.win_bet()

def dealer_wins(chips):
    print("Dealer wins!")
    chips.lose_bet()

def push(chips):
    chips.total += chips.bet
    chips.bet = 0
    print("It's a tie! Push.")
