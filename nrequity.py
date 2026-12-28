import sys
import random
from lookup import fast7
from itertools import combinations , combinations_with_replacement
from montecarloequity import fulldeck ,cardinput
import json
from pathlib import Path


#This enclosed code was written by AI because I didn't figure the logic out I just pasted this code in.
if getattr(sys, "frozen", False):
    base = Path(sys.executable).parent
else:
    base = Path(__file__).parent
RFile = base / "ranking.json"
#This enclosed code was written by AI because I didn't figure the logic out I just pasted this code in.



def handcalss(combo):
    (r1, s1),(r2, s2) =combo
    return(max(r1, r2), min(r1,r2), s1 ==s2)

def vsrandom(hands, trials):
    deck =[ c for c in fulldeck() if c not in hands]
    score = 0
    for _ in range (trials):
        drawn= random.sample(deck, 7)
        board = drawn [:5]
        opp =drawn[5:]
        a =fast7(list(hands)+board)
        b =fast7(opp+board)
        if a> b:
            score =score+1
        if a==b:
            score = score +0.5
    return score/trials


def exactq(hole ,boards, opp_range):
    known =hole +boards
    deck = [c for c in fulldeck() if c not in known]
    hands = [h for h in opp_range if h[0] not in known and h[1] not in known]
    missing = 5 - len(boards)
    wins =draws = total = 0
    for extra in combinations(deck,missing):
        fboard = boards +list(extra)
        mine = fast7(hole + fboard)
        for h in hands:
            if h[0] in extra or h[1] in extra:
                continue
            total += 1
            theirc = fast7(list(h) + fboard)
            if mine > theirc:
                wins += 1
            if mine == theirc:
                draws = draws +1
    return wins/total, draws/total, 1 - (wins + draws)/total




def loadr():
    if RFile.exists():
        with open(RFile, "r") as y:
            data = json.load(y)
        return[((r1,s1),(r2,s2))for (r1,s1),(r2,s2)in data]
    ranking = rbuilder()
    with open(RFile, "w") as y:
        json.dump(ranking, y)
    return ranking

def rbuilder(trials = 3000):
    combos =list(combinations(fulldeck(), 2))
    stregnth = {}
    for combo in combos:
        key= handcalss(combo)
        if key not in stregnth:
            stregnth[key] = vsrandom(combo, trials)
    combos.sort(key=lambda c: stregnth[handcalss(c)], reverse =True)
    return combos

def toprange(ranking, percent):
    count = int(len(ranking)*percent/100)
    return ranking[:count]


def hanfpicker(hands, used):
    for _ in range (50):
        h = random.choice(hands)
        if  h[0] not in used and h[1] not in used:
            return h
    return None

def requity(hole, boards, opponenet_range, opponents, trials=1000000):
    known = hole + boards
    deck = [c for c in fulldeck() if c not in known]
    hands = [h for h in opponenet_range if h[0] not in known and h[1] not in known]
    missing = 5- len(boards)
    wins = draws = counted = 0
    for _ in range(trials):
        drawn= random.sample(deck, missing)
        fboard = boards +drawn
        usedc = set(known +drawn)
        enemy =[]
        for seat in range(opponents):
            h = hanfpicker(hands, usedc)
            if h is None:
                break
            usedc.add(h[1])
            usedc.add(h[0])
            enemy.append(list(h))
        if len(enemy) < opponents:
            continue
        counted = counted + 1
        mine = fast7(hole + fboard)
        best = max(fast7(e+fboard) for e in enemy)
        if mine > best:
            wins = wins+1
        if best == mine:
            draws = draws + 1
    return wins/counted ,draws/counted, 1- (wins+draws)/counted

def podds(pot, win , call, tie):
    equity = win +tie/2
    neededmin = call/ (pot+call)
    expv = equity*(pot+call)-call
    return equity, neededmin, expv

def main():
    hole = cardinput("Your cards in the form Ah ks  :")
    boards= cardinput("Enter your board cards or enter if 0  :")
    opponents = int(input("How many opponents  :"))
    percent =float(input("Players on play the top ____% of hands  :"))
    allcards =hole +boards
    if len (hole) != 2:
        print("Only two hole cards allowed bruh.")
        main()
        return
    if len(boards) > 5 or len(boards )< 0 or len(boards) == 1 or len(boards) == 2:
        print("Make sure the board cards are either 0, 3, 4, or 5 cards only.")
        main()
        return
    if len(set(allcards)) != len(allcards):
        print("Make sure theres no repeated cards at all.")
        main()
        return
    if hole is None or boards is None:
        return
    print("ranking da hands pls wait.")
    ranking = loadr()
    opprange = toprange(ranking, percent)
    if opponents == 1 and len(boards)  >= 3:
        win, tie, lose = exactq(hole, boards, opprange)
        print("(excat)")
    else:
        win, tie ,lose = requity(hole, boards, opprange, opponents)
        print("(estimate)")
    print(f"Win: {win*100:.3f}%, Loss: {lose*100:.3f}%, Draw: {tie*100:.3f}% ")
    potinptxt="Pot size including all bets. (Enter to skip odds.)"
    pottxt=input(potinptxt)
    nthn=""
    if pottxt != nthn:
        pot = int(pottxt)
        call = int(input("Amount you want to call (whole num):  "))
        if pot < 0 or call == 0 or call<0:
            print("Pot has to be equal to or more twhan 0 and call has to be more than 0.")
            main()
            return
        equity, neededmin, expv = podds(pot, win, call , tie)
        print(f"Profitable eq:  {equity*100:.2f} U need to call: {neededmin*100:.2f}")
        if expv > 0:
            print(f"Calling gives you profit. {expv:.2f} EV on average.")
        else:
            print(f"Calling loses you money. {expv:.2f} EV on average.")
    againinput = input("Do you want to go again?  [Y]/[N]:  ")
    x = againinput.upper()
    print(x)
    if x == "Y":
        print("Sure , lets go.")
        main()
    if x == "N":
        print("Alr, cya nxt time.")
        return

if __name__ == "__main__":
    main()
    input("Press enter to close:  ")