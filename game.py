from card import Card
import random

class HighLowGame:
    def __init__(self, logger=None):
        self.logger = logger
        suits = ['hearts', 'diamonds', 'spades', 'clubs']
        values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
        names = ['ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'jack', 'queen', 'king']
        self.deck = [
            Card(values[i-1], suit, f"assets/{names[i-1]}_{suit}.jpg")
            for i in values
            for suit in suits
        ]

        random.shuffle(self.deck)

        # create 9 piles, each with one face-up card
        self.piles = [[self.deck.pop()] for _ in range(9)]

        # dead pile
        self.dead = []

    def log(self, message):
        """Call this to log messages if a logger exists."""
        if self.logger:
            self.logger(message)

    def show_piles(self):
        for i, pile in enumerate(self.piles):
            if pile:  # active pile
                print(f"Pile {i+1}: {pile[-1]}")
            else:
                print(f"Pile {i+1}: [DEAD]")

    def guess(self, index, prediction):
        if index < 0 or index >= len(self.piles):
            print("Invalid pile index.")
            return

        if not self.piles[index]:
            self.log("Selected pile is dead. Choose another pile.")
            return
        
        if not self.deck:
            print("No more cards in the deck.")
            return

        top_card = self.piles[index][-1]
        new_card = self.deck.pop()

        self.log(f"Top card was {top_card}.")
        self.log(f"New card is {new_card}.")

        if prediction == "higher":
            correct = new_card.value > top_card.value
        elif prediction == "lower":
            correct = new_card.value < top_card.value
        else:
            print("Invalid prediction.")
            return

        if correct:
            # correct guess → card placed on pile
            self.piles[index].append(new_card)
            self.log("Correct!")
            self.log("------------")
        else:
            # wrong guess → pile dies
            self.dead.append(new_card)
            self.piles[index] = []
            self.log("Wrong! Pile is now dead.")
            self.log("------------")

    def game_over(self):
        active_piles = any(self.piles)
        has_cards = bool(self.deck)
        return not active_piles or not has_cards
    
game = HighLowGame()

game.show_piles()
game.guess(0, "higher")
game.show_piles()

if game.game_over():
    print("Game finished!")