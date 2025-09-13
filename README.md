# Blackjack Game 🎴♠♥♦♣

A simple command-line Blackjack game implemented in Python.  
Players start with a chip balance, place bets, and play rounds of Blackjack against the dealer.  
The game includes support for **Hit**, **Stand**, **Double Down**, and **Insurance**.

---

## 📂 Project Structure
```
.
├── card.py       # Card class (rank, suit, value)
├── chip.py       # Chip class (handles bets, wins, losses)
├── deck.py       # Deck class (creates, shuffles, deals cards)
├── hand.py       # Hand class (cards, total value, Ace adjustment)
├── gameplay.py   # Game logic functions (take_bet, hit, insurance, turns, results)
├── main.py       # Entry point: runs the game loop
```

---

## 🚀 Features
- **Card & Deck system** – Multiple decks shuffled and dealt randomly.  
- **Chip management** – Players start with a default balance (1000 chips), place bets, and their total updates correctly.  
- **Gameplay options**:
  - Hit (draw another card)
  - Stand (end turn)
  - Double Down (double the bet, draw exactly one more card)
  - Insurance (side bet when dealer shows Ace; pays 2:1 if dealer has Blackjack)
- **Ace adjustment** – Hand value automatically adjusts Aces from 11 → 1 to prevent bust.  
- **Dealer rules** – Dealer must hit until at least 17.  
- **Endgame outcomes** – Player win, dealer win, push (tie), busts, insurance settlement.  
- **Replay option** – Play multiple rounds until the player chooses to quit.

---

## ▶️ How to Run
1. Clone or download the repository:
   ```bash
   git clone https://github.com/yourusername/blackjack-game.git
   cd blackjack-game
   ```
2. Run the main file:
   ```bash
   python -m main
   ```
   or simply:
   ```bash
   python main.py
   ```

---

## 📝 Rules Implemented
- Player starts with **1000 chips** by default.  
- Place a bet at the beginning of each round.  
- Dealer and player each get two cards (one dealer card hidden).  
- Blackjack payouts and insurance follow simplified rules:  
  - **Insurance**: costs half the bet, pays **2:1** if dealer has Blackjack.  
  - **Double Down**: doubles the bet, draws one card, then ends turn.  
  - **Bust**: going over 21 loses the round immediately.  
  - **Push**: tie results in a refund of the bet.  

---

## 🔮 Possible Improvements
- Add **splitting** option when the player’s first two cards match.  
- Track statistics across multiple rounds (wins, losses, pushes).  
- Add **blackjack payout (3:2)** for natural Blackjack.  
- Reset / reshuffle the deck automatically after a number of rounds.

---

## 📜 License
This project is free to use and modify for learning purposes.  
