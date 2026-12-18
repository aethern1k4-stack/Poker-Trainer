from evaluato import parse, standard as handst, nonstandard7 as nhand


def hand(text):
    return [parse(card) for card in text.split()]


assert handst(hand("2h 5h 7h 9h Jh"))  > handst(hand("5s 6d 7c 8h 9s"))
assert handst(hand("2s 3d 4c 5h 6s"))  > handst(hand("As 2d 3c 4h 5s"))
assert handst(hand("Qc Qd As 5s 7h"))  > handst(hand("Qs Qh Kd 3d 6h"))
assert nhand(hand("Ks Kd Kc 7h 7s 7d 2c"))[:3] == (6, 13, 7)
assert nhand(hand("As Ad Kc Kh Qs Qd 2c")) == (2, 14, 13 ,12)
assert nhand(hand("As Ks Qs Js Ts 2d 3h"))==(8,14)
assert handst(hand("As Kh 9c 5h 2s")) == handst(hand("Ad Kc 9d 5s 2c"))


#these lines above are just ttests to check if the poker logic works as it should eg higher straight beat lower straight
#e.g. ace kicker beats king kicker or stuff like that.

print("yaya survived da tests.")

#tested it and tests passed and will add more complicated tests later.q