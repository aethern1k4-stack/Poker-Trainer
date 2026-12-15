#this is the lookup table file

from itertools import combinations, combinations_with_replacement
from evaluato import standard, nonstandard7

NOTFLUSH = {}
FLUSH = {}
CACHE = {}
FAKESUITS = "hdscs"



for ranks in combinations_with_replacement(range(14,1,-1), 5):
    if ranks[0]==ranks[4]:
        continue
    NOTFLUSH[ranks]= standard(list(zip(ranks, FAKESUITS)))


#for the not flsuh table ^

for ranks in combinations(range(14, 1 ,-1),5):
    FLUSH[ranks]= standard([(r, "h")for r in ranks])

#for the flsuh table ^

def fast7(cards):
    for suit in "hsdc":
        suitedup = [r for r, s in cards if s==suit]    #<------ did u catch the ref
        if len (suitedup) >= 5:
            suitedup.sort(reverse=True)
            return max(FLUSH[c] for c in combinations(suitedup, 5))
    ranks=tuple(sorted((r for r, s in cards), reverse=True))
    if ranks not in CACHE:
        CACHE[ranks] =max(NOTFLUSH[c] for c in combinations(ranks, 5))
    return CACHE[ranks]

print(len(FLUSH),len(NOTFLUSH))