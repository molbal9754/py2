#--------------------------
'''
    A kereses_a_listaban nevű függvény.
    Első bemeneti paraméter egy lista,
    második bemeneti paraméter egy szám.
    A visszatérési érték a paraméterként megadott szám
        első előfordulási helye a listában.
    
    A visszatérési érték None, ha a szám nics benne a listában.
'''
def kereses_a_listaban(lista, szam):
    if szam in lista:
        return lista.index(szam)
    return None

#--------------------------
'''
    A faktorialis nevű függvény,
    visszatér a paraméterként megkapott szám faktoriálisával.
'''
def faktorialis(n):
    if n < 0:
        return None 
    eredmeny = 1
    for i in range(1, n + 1):
        eredmeny *= i
    return eredmeny

#--------------------------
''' 
    A legkisebb nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista legkisebb számával.
    Üres lista esetén None a visszatérési érték.
    
    A feladat megoldása során nem használhatod a min() függvényt!
'''
def legkisebb(lista):
    if not lista:
        return None
    legk = lista[0]
    for szam in lista[1:]:
        if szam < legk:
            legk = szam
    return legk

#--------------------------
'''
    A benne_van_a_listaban nevű függvény,
    első paraméterként egy listát kap,
    második paraméterként egy számot.
    A visszatérési érték True, ha  a szám benne van a listában.
    A visszatérési érték False, ha  a szám nics benne a listában.
    
    Üres lista esetén a visszatérési érték False.
'''
def benne_van_a_listaban(lista, szam):
    for elem in lista:
        if elem == szam:
            return True
    return False

#--------------------------
''' 
    Az utolso_karakter nevű függvény,
    paraméterként egy stringet kap és
    visszatér az adott string utolso karakterével.
    
    Üres string esetén None a visszatérési érték.
'''
def utolso_karakter(szoveg):
    if szoveg == "":
        return None
    return szoveg[-1]

#--------------------------
''' 
    A parosok_szama  nevű függvény,
    visszatér egy számokat tartalmazó lista páros számainak számával.
    
    Üres lista esetén 0 a visszatérési érték.
'''
def parosok_szama(lista):
    db = 0
    for szam in lista:
        if szam % 2 == 0:
            db += 1
    return db

#--------------------------
'''
    A parosok_kivalogatasa nevű függvény,
    visszatér egy listával, 
        amely a paraméterként átadott számokat tartalmazó lista
        páros számait tartalmazza.
'''
def parosok_kivalogatasa(lista):
    parosok = []
    for szam in lista:
        if szam % 2 == 0:
            parosok.append(szam)
    return parosok

#--------------------------
''' 
    A legnagyobb  nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista legnagyobb számával.
    Üres lista esetén None a visszatérési érték.

    A feladat megoldása során nem használhatod a max függvényt!
'''
def legnagyobb(lista):
    if not lista:
        return None
    legnagyobb_szam = lista[0]
    for szam in lista[1:]:
        if szam > legnagyobb_szam:
            legnagyobb_szam = szam
    return legnagyobb_szam

#--------------------------
'''
    A negativok_kivalogatasa nevű függvény,
    visszatér egy listával, 
      amely a paraméterként átadott számokat tartalmazó lista
      negatív számait tartalmazza.
'''
def negativok_kivalogatasa(lista):
    negativok = []
    for szam in lista:
        if szam < 0:
            negativok.append(szam)
    return negativok


#--------------------------
''' 
    A pozitivok_kivalogatasa nevű függvény,
    visszatér egy listával, 
        amely a paraméterként átadott számokat tartalmazó lista
        pozitiv számait tartalmazza. 
'''
def pozitivok_kivalogatasa(lista):
    pozitivok = []
    for szam in lista:
        if szam > 0:
            pozitivok.append(szam)
    return pozitivok

#--------------------------
''' 
    Az osszeg  nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista számainak összegével.
    Üres lista esetén 0 a visszatérési érték.
    A feladat megoldása során nem használhatod a sum() függvényt!
'''
def osszeg(lista):
    eredmeny = 0
    for szam in lista:
        eredmeny += szam
    return eredmeny

#--------------------------
'''
    A kereses_a_stringben nevű függvény,
    első paraméterként egy sztringet kap,
    második paraméterként egy betüt.
    Visszatérési érték a paraméterként megadott betü
        első előfordulási helye a stringben. 
    
    A visszatérési érték None, ha a betü nics benne a stringben.
'''
def kereses_a_stringben(szoveg, betu):
    for index, karakter in enumerate(szoveg):
        if karakter == betu:
            return index
    return None

#--------------------------
''' 
    A negativok_szama nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér egy számokat tartalmazó lista negativ számainak számával.
    
    Üres lista esetén 0 a visszatérési érték.
'''
def negativok_szama(lista):
    szamlalo = 0
    for szam in lista:
        if szam < 0:
            szamlalo += 1
    return szamlalo

#--------------------------
''' 
    A szorzat  nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista számainak szorzatával.
    
    Üres lista esetén 1 a visszatérési érték.
'''
def szorzat(lista):
    eredmeny = 1
    for szam in lista:
        eredmeny *= szam
    return eredmeny

#--------------------------
''' 
    Az elso_karakter nevű függvény,
    paraméterként egy stringet kap és
    visszatér a string első karakterével.
    
    Üres string esetén None a visszatérési érték.
'''
def elso_karakter(szoveg):
    if szoveg == "":
        return None
    return szoveg[0]

#--------------------------
''' 
    A pozitivok_szama nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér egy számokat tartalmazó lista pozitív számainak számával.
    
    Üres lista esetén 0 a visszatérési érték.
'''
def pozitivok_szama(lista):
    szamlalo = 0
    for szam in lista:
        if szam > 0:
            szamlalo += 1
    return szamlalo

#--------------------------
''' 
    A lista_atlag nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista számainak átlagával.
'''
import statistics

def lista_atlag(szam_lista):
    return statistics.mean(szam_lista) if szam_lista else 0


#--------------------------
'''
    A benne_van_a_stringben nevű függvény.
    első paraméterként egy stringet kap,
    második paraméterként egy betüt.
    Visszatérési értéke True, ha  a betü benne van a stringben.
    A visszatérési érték False, ha  a betü nics benne a stringben.
'''
def benne_van_a_stringben(szoveg, betu):
    for karakter in szoveg:
        if karakter == betu:
            return True
    return False

#--------------------------
'''
    A paratlanok_kivalogatasa nevű függvény,
    visszatér egy listával, 
        amely a paraméterként átadott számokat tartalmazó lista
        páratlan számait tartalmazza.
'''
def paratlanok_kivalogatasa(lista):
    paratlanok = []
    for szam in lista:
        if szam % 2 != 0:
            paratlanok.append(szam)
    return paratlanok

#--------------------------
''' 
    A paratlanok_szama nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér egy számokat tartalmazó lista páros számainak számával.
    
    Üres lista esetén 0 a visszatérési érték.
'''
def paratlanok_szama(lista):
    szamlalo = 0
    for szam in lista:
        if szam % 2 != 0:
            szamlalo += 1
    return szamlalo

#======================================================================================================================C:\Users\Bazsi\Downloads\python2-main