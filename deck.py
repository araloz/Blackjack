from .card import Card
import random

suits = ("Hearts", "Diamonds", "Spades", "Clubs")
ranks = ("Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Jack", "Queen", "King", "Ace")

class Deck():

    def __init__(self):
        self.allCards = []

        for x in range(7):
            for suit in suits:
                for rank in ranks:
                    self.allCards.append(Card(suit, rank))

        self.shuffle()
        mid = len(self.allCards) // 2
        self.leftCards = self.allCards[:mid]  # keep only half the deck
        self.rightCards = self.allCards[mid:]  # keep only half the deck

    def __str__(self):
        deckComp = ''  # start with an empty string
        for card in self.allCards:
            deckComp += '\n ' + card.__str__()  # add each card object's print string
        return "The deck has:" + deckComp

    def shuffle(self):
        random.shuffle(self.allCards)  # shuffles internally : no return

    def deal(self):
        if len(self.leftCards) != 0:
            return self.leftCards.pop(0)  # deal from the top (beginning) of the right deck
        else:
            return self.rightCards.pop(0)  # deal from the top (beginning) of the left deck