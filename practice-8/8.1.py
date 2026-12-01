suits =["Clubs", "Diamond", "Hearts", "Spades"]

deck = []
for suit in suits:
    for value in range(1, 14):
        deck.append((value, suit))

for value , suit in deck:
    if value ==1:
        name = "Ace"
    elif value == 11:
        name = "Jack"
    elif value == 12:
        name = "queen"
    elif value == 13:
        name = "king"
    else:
        name = str(value)
    print(name, "of", suit)