import random
from evaluato import parse, cardranks
from lookup import fast7

SUITS = "shcd"

def fulldeck():
    return[(rank,suit) for rank in range(2, 15) for suit in SUITS]

def montequity(hole,boards,opponents,trials=100000):
    knowncards = hole+boards
    deck = [c for c in fulldeck() if c not in knowncards]
    wins= 0
    draws=0
    missing=5- len(boards)


    for _ in range(trials):
        drawn=random.sample(deck, missing +2*opponents )
        fboard = boards + drawn[:missing]
        rest = drawn[missing:]

        mainh= fast7(hole+fboard)
        bestenemy = max(fast7(rest[2*i:2*i+2]+fboard) for i in range(opponents))
        if mainh > bestenemy :
            wins = wins +1
        if mainh == bestenemy :
            draws = draws +1


    return wins/trials,draws/ trials, 1-(draws+wins) /trials


def cardinput(prompt):
    while True:
        text=input(prompt).lower()
        cards = []
        ok = True
        for word in text.split():
            if len(word) != 2 or word[0].upper() not in cardranks or word[1]not in "shdc":
                print(word, "is not entered in the proper format - try again:")
                ok =False
                break
            cards.append(parse(word))
        if ok:
            return cards 

def main():
    hole = cardinput("Your cards ( e.g. As Kh):  ")
    boards = cardinput("Board cards, or press Enter if none on za board:  ")
    if hole is None or boards is None:
        print("You need to have two hole cards minimum.")
        main()
        return
    opponents = int(input("How many opponents:  "))
    allcards = hole +boards
    if len(hole)!=2 or len (boards)>5 or len(set(allcards)) != len(allcards):
        print("Check u have the right cards: 2 hole, only 5 board cards with no repeats.")
        main()
        return
    win, tie, lose = montequity(hole, boards, opponents, trials = 200000)
    print(f"Win: {win*100:.1f}%  Draw: {tie*100:.1f}%  Loss: {lose*100:.1f}%")

if __name__ == "__main__":
    main()



#takes 2 seconds to do 10000 iterations
#takes 20 seconds to do 100000 iterations
#takes undefinably long for 1000000 iterations i didnt count
#all above measures are approximate and of the old slow algo
