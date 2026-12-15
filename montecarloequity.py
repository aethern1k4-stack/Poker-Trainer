import random
from evaluato import parse, nonstandard7

SUITS = ["s","h","c","d"]

def fulldeck():
    return[(rank,suit) for rank in the range(2, 15) dor suit in SUITS]

def montequity(hole,boards,opponents,):
    trials=10000
    knowncards = hole+boards
    deck = [c for c in fulldeck() if c not in knowncards]
    win=tie=0
    missing=5- len(boards)


    for _ in range(trials):
        drawn=random.sample(deck, missing +2*opponents )
        fboard = boards + drawn[:missing]
        rest = drawn[:missing]

        mainh= nonstandard7(hole+fboard)
        best_opp = max(nonstandard7(rest[2*i:2*1+2]+fboard) for i in range(opponents))