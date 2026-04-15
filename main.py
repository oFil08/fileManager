from RowerManager import *

def menu():
    options = ['Wyświetl wszystkie rowery', 'Wyświetl tylko dostępne rowery', 'Wyszukaj rower po identyfikatorze', 'Wypożycz rower', 'Zwróć rower', 'Oblicz koszt wypożyczenia wybranego roweru', 'Wyświetl statystyki wypożyczalni', 'Zakończ program i zapisz dane']
    print("\n".join([f"{i+1}. {option}" for i, option in enumerate(options)]))
    while True:
        answer = int(input())

        if answer >= 1 and answer <=8:
            return answer
        print("niepoprawny wybór!")

manager = BikeManager("save.txt")

def o1():
    print("\n".join(map(lambda x: x.toString(), manager.bikes)))

def o2():
    print("\n".join(map(lambda x: x.toString(), manager.getAvailableBikes())))

def o3():
    rid = input("Podaj identyfikator szukanego roweru: ")

    try:
        print(manager.bikes[manager.findBike(rid)].toString())
    except(Exception):
        print("nie udało się znaleźć podanego roweru")

def o4():
    id = input("Podaj identyfikator roweru, który chcesz wypożyczyć: ")
    hours = int(input("na ile godzin chciałbyś wypożyczyć rower? "))

    try:
        manager.bikes[manager.findBike(id)].hours = hours
    except(Exception):
        print("coś poszło nie tak, czy na pewno wpisałeś dobry identyfikator?")
        return
    
    print("pomyślnie wypożyczono rower")

def o5():
    id = input("Podaj identyfikator roweru, który chcesz zwrócić: ")

    try:
        manager.bikes[manager.findBike(id)].hours = 0
    except(Exception):
        print("coś poszło nie tak, czy na pewno wpisałeś dobry identyfikator?")
        return
    
    print("pomyślnie zwrócono rower")

def o6():
    id = input("Podaj identyfikator roweru, którego cenę chcesz obliczyć: ")

    try:
        print(manager.bikes[manager.findBike(id)].price)
    except(Exception):
        print("coś poszło nie tak, czy na pewno wpisałeś dobry identyfikator?")
        return

def o7():
    numOfBikes = len(manager.bikes)
    numOfAvailableBikes = len(manager.getAvailableBikes())
    numOfRentedBikes = numOfBikes - numOfAvailableBikes
    avgCost = sum(x.cost for x in manager.bikes) / numOfBikes
    maxCost = max(x.cost for x in manager.bikes)
    print(f"Liczba rowerów: {numOfBikes}\nLiczba dostępnych: {numOfAvailableBikes}\nLiczba niedostępnych: {numOfRentedBikes}\nśrednia stawka godzinowa: {avgCost}\nnajdroższy rower ma stawkę: {maxCost}")

def o8():
    manager.save()

while True:
    choice = menu()
    if choice == 1: o1()
    if choice == 2: o2()
    if choice == 3: o3()
    if choice == 4: o4()
    if choice == 5: o5()
    if choice == 6: o6() 
    if choice == 7: o7()
    if choice == 8: 
        o8()
        break
