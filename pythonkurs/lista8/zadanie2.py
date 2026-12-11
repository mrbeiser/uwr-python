from collections import defaultdict as dd

def stworzslownik(slowo):
    dslowo = dd(int)
    for litera in slowo:
        dslowo[litera] += 1
    return dslowo

def ukladankaSlow(ztego,to):
    licz_ztego = stworzslownik(ztego)
    licz_to = stworzslownik(to)

    for i in licz_to:
        if licz_to[i] > licz_ztego[i]:
            return False
    return True
print(ukladankaSlow("karamba", "karaa"))
print(ukladankaSlow("lokomotywa", "motyl"))
print(ukladankaSlow("motyl", "lokomotywa"))
