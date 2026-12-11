class ListItem :
    def __init__ ( self , value ):
        self . val = value
        self . next = None

L = ListItem(5)
L.next = ListItem(125)
L.next.next = ListItem(45)
L.next.next.next = ListItem(2512)

L1 = ListItem(-5)
L1.next = ListItem(-125)
L1.next.next = ListItem(-45)
L1.next.next.next = ListItem(-2512)



def wypisz(lista):
    while lista != None:
        print(lista.val)
        lista = lista.next


def dodajKoniec(nval,lista):
    nowy = ListItem(nval)
    if lista == None:
        return nowy

    pom = lista
    while pom.next != None:
        pom = pom.next
    pom.next = nowy
    return lista

def usunKoniec(lista):
    if lista is None:
        return None
    if lista.next is None:
        return None
    pom = lista
    while pom.next.next != None:
        pom = pom.next
    pom.next = None
    return lista

def dodajListy(lista1,lista2):
    if lista1 is None:
        return lista2
    pom = lista1
    while pom.next != None:
        pom = pom.next
    pom.next = lista2
    return lista1

def wypiszOdwrotnie(lista):
    if lista != None:
        wypiszOdwrotnie(lista.next)
        print(lista.val)

def odwroc(lista):
    poprz = None
    pom = lista
    while pom != None:
        nast = pom.next
        pom.next = poprz
        poprz = pom
        pom = nast
    return poprz


wypisz(odwroc(L))


