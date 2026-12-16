from collections import Counter
from itertools import combinations

cardranks = ["2","3","4","5","6","7","8","9","T","J","Q","K","A"]

def parse(inptext):
    RANK = cardranks.index(inptext[0].upper()) + 2
    return( RANK, inptext[0])


def standard(cardsin):
    counted = Counter(r for r, s in cardsin)
    posgroups = sorted(counted, key=lambda r: (counted[r], r), reverse=True)
    mranks = [counted[r] for r in posgroups]

    is_flush = len({s for r, s in cardsin}) == 1 and len(cardsin)==5
    is_straight=len(posgroups) == 5 and posgroups[0]-posgroups[4]==4
    high=posgroups[0]
    if posgroups == [14,5,4,3,2]:
        is_straight = True
        high= 5;

    if is_straight and is_flush:
        return(8, high)
    if mranks == [4, 1]:
        return(7, *posgroups)
    if mranks == [3, 2]:
        return(6, *posgroups)
    if is_flush:
        return(5, *posgroups)
    if is_straight:
        return(4, high)
    if mranks == [3, 1, 1]:
        return(3, *posgroups)
    if mranks == [2, 2, 1]:
        return(2, *posgroups)
    if mranks == [2, 1, 1, 1]:
        return(1, *posgroups)
    return (0, *posgroups)

def nonstandard7(cardsin):
    return max(standard(h)for h in combinations(cardsin, 5))