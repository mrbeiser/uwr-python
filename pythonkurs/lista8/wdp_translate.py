import random
from collections import defaultdict as dd

pol_ang = dd(lambda:[])
eng = dd(int)
for x in open('pol_ang.txt', encoding='utf-8'):
    x = x.strip()
    L = x.split('=')
    if len(L) != 2:
        continue    
    pol, ang = L
    pol_ang[pol].append(ang)

for x in open('brown.txt', encoding='utf-8'):
    x = x.strip().lower()
    L = x.split()
    for i in L:
        eng[i] += 1

def tlumacz(polskie):
    wynik = []
    for s in polskie:
        if s in pol_ang:
            mostpopular = []
            for i in pol_ang[s]:
                if i in eng.keys():
                    candidate, value = (i, eng[i])
                    if len(mostpopular) <= 0:
                        mostpopular.append((candidate,value))
                        continue

                    popularcount = mostpopular[0][1]
                    if value > popularcount:
                        mostpopular = [(candidate, value)]
                    elif value == popularcount:
                        mostpopular.append((candidate,value))
            if len(mostpopular) >= 1:
                wynik.append(random.choice(mostpopular)[0])
            else:
                wynik.append(random.choice(pol_ang[s]))
        else:
            wynik.append('[?]')
    return ' '.join(wynik)
    
zdanie = 'chłopak z podlasia'.split()

for i in range(1):
    print (tlumacz(zdanie))

