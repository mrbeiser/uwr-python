import random
from turtle import *

kolorki = ['red','green', 'blue']
def kolor(lista):
    if not lista:
        return (random.randint(1,255)/255,random.randint(1,255)/255,random.randint(1,255)/255)

    return random.choice(lista)

def kwadrat(bok):
    begin_fill()
    for i in range(4):
      fd(bok)
      rt(90)
    end_fill()
    
def murek(s,bok):
  for a in s:
     if a == 'f':
         kwadrat(bok)
         fd(bok)
     elif a == 'b':
         kwadrat(bok)
         fd(bok)         
     elif a == 'l':
         bk(bok)
         lt(90)
     elif a == 'r':
        rt(90)
        fd(bok)
     elif a == 'k':
        kolorek = kolor(kolorki)
        color('black',kolorek)
     elif a == 'q':
         kolorek = kolor([])
         color('black', kolorek)


def zbudujkwadrat(bok):
    wynik = 'q'
    for i in range(4):
        for j in range(bok):
            wynik += 'f'
            wynik += 'q'
        wynik+='l'
    return wynik

def zbudujspiralke(bok):
    wynik = 'kl'
    currentbok = bok
    while currentbok>0:
        for i in range(currentbok):
            wynik += 'f'
            wynik += 'k'
        wynik += 'l'
        currentbok -=1
    return wynik


ht()

tracer(0,0) # szybkie rysowanie     
murek(zbudujkwadrat(20),10)
update() # uaktualnienie rysunku

input()
