from turtle import *
import random

tracer(0,1)
BOK = 10

def move(x,y):
    penup()
    goto(x,y)
    pendown()

def kwadrat(bok,kolor):
    fillcolor(kolor)
    pencolor(kolor)
    begin_fill()
    for i in range(4):
        fd(bok)
        rt(90)
    end_fill()



def normalny():
    x = 0
    for linia in open("niespodzianka.txt"):
        y=0
        for p in linia.split():
            r,g,b = p[1:-1].split(',')
            move(-200+x*BOK, -200+y*BOK)
            kwadrat(BOK,(int(r)/255,int(g)/255,int(b)/255))
            y+=1
        x+=1

def losowy():
    obraz = []
    for linia in open("niespodzianka.txt"):
        kolumna = []
        for p in linia.split():
            r, g, b = p[1:-1].split(',')
            kolumna.append((int(r)/255,int(g)/255,int(b)/255))
        if kolumna:
            obraz.append(kolumna)

    W, H = len(obraz), len(obraz[0])  # 63 kolumny, 52 piksele w kolumnie

    for i in range(10000):
        x1, y1 = random.randint(0, W - 1), random.randint(0, H - 1)
        x2, y2 = random.randint(0, W - 1), random.randint(0, H - 1)
        obraz[x1][y1], obraz[x2][y2] = obraz[x2][y2], obraz[x1][y1]

    if obraz:
        x=0
        for linia in obraz:
            y=0
            for p in linia:

                if(y%15):
                    update()

                r, g, b = p
                move(-200 + x * BOK, -200 + y * BOK)
                kwadrat(BOK, (r,g,b))
                y+=1
            x+=1

losowy()
update()
input()