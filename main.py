from .chip import Chip
from .deck import Deck
from .hand import Hand
from .gameplay import *

playing = True

print("Welcome to Blackjack!")

deck = Deck()
player_chips = Chip()  # remember the default value is 1000

while playing:

    player_hand = Hand()
    player_hand.add_card(deck.deal())
    player_hand.add_card(deck.deal())

    dealer_hand = Hand()
    dealer_hand.add_card(deck.deal())
    dealer_hand.add_card(deck.deal())

    take_bet(player_chips)
    show_some(player_hand, dealer_hand)


    if dealer_hand.cards[0].rank == "Ace":
        insurance(player_chips)

    if player_turn(deck, player_hand, player_chips) == False:
        player_chips.insurance_taken = False
        choice = input("Do you want to play again? Enter 'y' or 'n'").strip()
        if choice[0].lower() == 'y':
            playing = True
            continue
        else:
            print("Thanks for playing!")
            playing = False
            break

    if settle_insurance(dealer_hand, player_chips):
        show_all(player_hand, dealer_hand)
        choice = input("Do you want to play again? Enter 'y' or 'n'").strip()
        if choice[0].lower() == 'y':
            playing = True
            continue
        else:
            print("Thanks for playing!")
            playing = False
        
    if dealer_turn(deck, dealer_hand) > 21:
        player_wins(player_chips)
    else:
        show_all(player_hand, dealer_hand)

        if dealer_hand.value > player_hand.value:
            dealer_wins(player_chips)

        elif dealer_hand.value < player_hand.value:
            player_wins(player_chips)   
        else:
            push(player_chips)

    player_chips.insurance_taken = False

    print(f"\nPlayer's total chips are at: {player_chips.total}")
    choice = input("Do you want to play again? Enter 'y' or 'n'").strip()
    if choice[0].lower() == 'y':
        playing = True
    else:
        print("Thanks for playing!")
        playing = False
        break
