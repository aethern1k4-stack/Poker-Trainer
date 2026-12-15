import random
from evaluato import parse, nonstandard7

SUITS = ["s","h","c","d"]

def fulldeck():
    return[(rank,suit) for rank in range(2, 15) for suit in SUITS]

def montequity(hole,boards,opponents,):
    trials=10000
    knowncards = hole+boards
    deck = [c for c in fulldeck() if c not in knowncards]
    wins= 0
    draws=0
    missing=5- len(boards)


    for _ in range(trials):
        drawn=random.sample(deck, missing +2*opponents )
        fboard = boards + drawn[:missing]
        rest = drawn[:missing]

        mainh= nonstandard7(hole+fboard)
        bestenemy = max(nonstandard7(rest[2*i:2*1+2]+fboard) for i in range(opponents))
        if mainh > bestenemy :
            wins = wins +1
        if mainh == bestenemy :
            draws = draws +1

        return wins/trials,draws/ trials, 1-(draws+wins) /trials


hole = [parse(c) for c in "As Ad".split()]
boards=[]
print(montequity(hole,boards,opponents=1))