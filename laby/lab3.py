#%%
#zad 1
print("-----1-----")
liczba = float(input("Podaj liczbe: "))

if liczba > 0:
    print("wieksza od 0")
elif liczba < 0: 
    print("Mniejsza od 0")
else:
    print("rowna zero")
#%%
#%%
print("-----2-----")
for i in range(1,11):
    print(i)
    
while i<=10:
    print(i)
    i+=1
# %%
print("-----3-----")
liczby = [3,4,5,6,7]
suma = 0
for i in liczby:
    suma += i
    
print(suma)

# %%
#zad 4
liczby = [3,2,7,3,5,4,5]
for i in liczby:
    if i%2 == 0:
        print(i)

# %%
for i in liczby:
    if i == 7:
        break
    print(i)


# %%
liczby = [3,2,7,3,5,4,5]
counter = 0
for i in liczby:
    if i == 5:
        counter += 1

print(counter)

# %%
liczba = 10000
i = 1
suma_cyfr = 0
while i <= abs(liczba):
    suma_cyfr += 1
    i *= 10
    
print(suma_cyfr)

# %%
list = [3,2,7,3,5,4,5]
unique_list = []

for i in list:
    if i not in unique_list:
        unique_list.append(i)

print(sorted(unique_list))
# %%

import numpy as np
lista = []
to_append = 1

while to_append != 0.0:
    to_append = input("podaj liczbe: ")
    to_append = float(to_append)
    lista.append(to_append)
    
print(np.sum(lista))
print(np.mean(lista))
print(np.min(lista))
print(np.max(lista))
print(len(lista))

#HOMEWORK 11 i 12 na teamsie wyslac na plusa jako .py
# %%
