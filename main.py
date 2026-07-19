import sys
from random import random, shuffle


class Card:
    def __init__(self, name="", description=""):
        self.name = name or "card name"
        self.description = description

class CrewCard(Card):
    def __init__(self, name="crew card name", description=""):
        super().__init__(name, description)
        self.red = 0
        self.blue = 0
        self.yellow = 0

    def display_card(self, card, column=0):
        Cursor.move(5, 1 + column * 20)
        Cursor.bg_color(127, 127, 127)
        print(card.name)
        Cursor.reset()

        Cursor.move(6, 2 + column * 20)
        Cursor.color(255, 0, 0)
        print(str(card.red) + " Red")

        Cursor.move(7, 2 + column * 20)
        Cursor.color(255, 255, 0)
        print(str(card.yellow) + " Yellow")

        Cursor.move(8, 2 + column * 20)
        Cursor.color(0, 0, 255)
        print(str(card.blue) + " Blue")

        Cursor.reset()


class Deck:
    def __init__(self):
        self.cards = []
        self.visible_cards = []

    def draw_top_card(self):
        if self.cards:
            return self.cards.pop(0)
        return None

    def discard_to(self, card, face_up=True):
        self.cards.append(card)
        self.visible_cards = [card] if face_up else []

    def shuffle(self):
        shuffle(self.cards)

    def display(self):
        card_column = 0
        for card in self.cards:
            card.display_card(card, card_column)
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


def main():
    blank_card = CrewCard()
    hand_held_cards = Deck()
    hand_held_cards.cards = [blank_card, blank_card]

    Cursor.clear()  # Clear the terminal screen
    hand_held_cards.display()

if __name__ == "__main__":
    main()