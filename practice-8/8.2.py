import random

suits =["Clubs", "Diamonds", "Hearts", "Spades"]

def create_deck():
    deck = []
    for suit in suits:
        for value in range(1, 14):
            deck.append((value, suit))
    return deck

def print_deck(deck):
    for value, suit in deck:
        if value == 1:
            name = "Ace"
        elif value == 11:
            name = "Jack"
        elif value == 12:
            name = "Queen"
        elif value == 13:
            name = "King"
        else:
            name = str(value)
        print(name, "of", suit)

def shuffle(deck):
    for i in range(len(deck) -1, 0, -1):
        j = random.randint(0, i)
        deck[i], deck[j] = deck[j], deck[i]

deck = create_deck()
shuffle(deck)
print_deck(deck)