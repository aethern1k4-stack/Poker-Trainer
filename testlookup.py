import random
import time
from evaluato import nonstandard7
from lookup import fast7
deck =[(r,s) for r in range(2,15) for s in "shcd"]
hands=[random.sample(deck, 7 ) for _ in range(20000)]

for h in hands :
    assert fast7(h) == nonstandard7(h)
print("match")

start = time.perf_counter()
for h in hands: nonstandard7(h)
s_time = time.perf_counter() - start

start = time.perf_counter()
for h in hands: fast7(h)
f_time = time.perf_counter() - start

print("original is ", s_time, "updatee is ", f_time ,"." ,s_time/f_time, " times faster")