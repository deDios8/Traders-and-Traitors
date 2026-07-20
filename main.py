import sys
import json
from random import random, shuffle


class Card:
    def __init__(self, name="", description=""):
        self.name = name or "card name"
        self.description = description

class CrewCard(Card):
    def __init__(self, name="crew card name", description="", red=0, blue=0, yellow=0):
        super().__init__(name, description)
        self.red = red
        self.blue = blue
        self.yellow = yellow

    def display_stat(self, text, value, row, column, red, green, blue):
        Cursor.move(row, 1 + column * 20)
        Cursor.color(red, green, blue)
        Cursor.print_space(str(value), width=3, align="right")
        Cursor.print_space(" ", width=2, align="right")  # Add spacing between value and text
        Cursor.print_space(text, width=10, align="left")
        Cursor.reset()

    def display_card(self, card, row=5, column=0):
        Cursor.move(row, 1 + column * 20)
        Cursor.bg_color(127, 127, 127)
        Cursor.print_space(card.name)
        Cursor.reset()

        self.display_stat("Red", card.red, row + 1, column, 255, 0, 0)
        self.display_stat("Yellow", card.yellow, row + 2, column, 255, 255, 0)
        self.display_stat("Blue", card.blue, row + 3, column, 0, 0, 255)

        Cursor.reset()


class Deck:
    def __init__(self):
        self.cards = [] # The list of all cards in the deck, with the top card at index 0
        self.visible_cards = []

    def draw_card_from(self):
        if self.cards:
            return self.cards.pop(0)
        return None

    def add_card_to(self, card, face_up=True):
        self.cards.insert(0, card)
        self.visible_cards = [card] if face_up else []

    def shuffle(self):
        shuffle(self.cards)

    def display(self, row=5, column=0):
        card_column = 0
        for card in self.cards:
            card.display_card(card, row=row, column=column + card_column)
            card_column += 1


class Cursor:
    @staticmethod
    def move(row=0, column=0):
        print(f"\033[{row};{column}H", end="")

    @staticmethod
    def clear():
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()

    @staticmethod
    def reset():
        print("\033[0m", end="")

    @staticmethod
    def color(red=255, green=255, blue=255):
        print(f"\033[38;2;{red};{green};{blue}m", end="")

    @staticmethod
    def bg_color(red=255, green=255, blue=255):
        print(f"\033[48;2;{red};{green};{blue}m", end="")

    @staticmethod
    def print_space(text=" ", width=10, align="left", padding=" "):
        if align == "left":
            print(text.ljust(width, padding), end="")
        elif align == "right":
            print(text.rjust(width, padding), end="")
        elif align == "center":
            print(text.center(width, padding), end="")

    @staticmethod
    def print_box(text="text", width=10, align="left", padding=" "):
        if align == "left":
            print("┌" + "─" * width + "┐")
            print("│" + text.ljust(width, padding) + "│")
            print("└" + "─" * width + "┘", end="")
        elif align == "right":
            print("┌" + "─" * width + "┐")
            print("│" + text.rjust(width, padding) + "│")
            print("└" + "─" * width + "┘", end="")
        elif align == "center":
            print("┌" + "─" * width + "┐")
            print("│" + text.center(width, padding) + "│")
            print("└" + "─" * width + "┘", end="")


class DeckIO:
    @staticmethod
    def save_deck(deck, filename):
        with open(filename, "w") as f:
            json.dump([card.__dict__ for card in deck.cards], f)

    @staticmethod
    def load(filename):
        with open(filename, "r") as f:
            cards_data = json.load(f)
        deck = Deck()
        for card_data in cards_data:
            deck.cards.append(CrewCard(**card_data))
        return deck


def main():
    draw_deck = DeckIO.load("starting_deck.json")
    draw_deck.shuffle()
    hand_held_cards = Deck()
    hand_held_cards.add_card_to(draw_deck.draw_card_from())

    Cursor.clear()  # Clear the terminal screen
    print("hand held cards")
    hand_held_cards.display(2)
    print()
    print("draw deck")
    draw_deck.display(7)




if __name__ == "__main__":
    main()
    print()
