#%%
def zliczanie(lista):
    dod = 0
    uj = 0
    z = 0
    for liczba in lista:
        if liczba>0:
            dod += 1
        if liczba <0:
            uj += 1
        if liczba == 0:
            z += 1
    return dod, uj, z

print(zliczanie(lista=[3,-2,5,-1,0,7]))
        

#%%
import numpy as np
def pobierz_dane():
    dane = input("Podaj liczby calkowite oddzielone spacja").split()
    lista = []
    for liczba in dane:
        try:
            lista.append(int(liczba))
        except ValueError:
            print(f"pominięto nie-liczby: {liczba}")
    return lista

output = pobierz_dane()
print(np.min(output))
print(np.median(output))

# %%
#ZAD3

def el_counter(lista):
    slowniczek = {}
    for i in lista:
        if i not in slowniczek:
            slowniczek[i]=1
        else:
            slowniczek[i]+=1
    return slowniczek

el_counter(lista=["a", "b", "a", "c", "b", "a"])
    
# %%
#ZAD 4
def pobierz_dane():
    slowniczek = {
        "parzyste": [],
        "nieparzyste": []
    }
    dane = input("Podaj liczby calkowite oddzielone spacja").split()
    lista = []
    for num in dane:
        try:
            lista.append(int(num))
        except ValueError:
            print(f"pominięto nie-liczby: {num}")
    
    for i in lista:
        if i%2 == 0:
            slowniczek["parzyste"].append(i)
        else:
            slowniczek["nieparzyste"].append(i)
    return slowniczek

pobierz_dane()
    
    

# %%
#ZAD 5

def ignore_nonnumeric(list):
    list_clean = []
    for i in list:
        if not isinstance(i, (int,float)):
            continue
        else:
            list_clean.append(i)
            
    avg = np.average(list_clean)
    return avg

ignore_nonnumeric([3,4,5,"yarrr", "string", 'c'])

# %%
#ZAD6

def dzielenie(licznik, mianownik=1):
    try:
        l = float(licznik)
        m = float(mianownik)
        return l/m
    except ZeroDivisionError:
        return "Cholero nie dziel przez zero"
    except ValueError:
        return "To nie liczba"
    
print(dzielenie(13,4))
print(dzielenie(12))
print(dzielenie(3,0))
print(dzielenie("x", 2))

# %%
#KALKULATOR
def calc():
    a = float(input("podaj 1 liczbe: "))
    b = float(input("podaj 2 lizcbe: "))
    dzialanie = input("podaj dzialanie(+ - * / **)")
    
