prve_cislo = int(input("Zadaj prve cislo: "))
druhe_cislo = int(input("Zadaj druhe cislo: "))
cinnost = input("aka uloha?: ")

if cinnost == "scitanie":
    print(prve_cislo + druhe_cislo)

elif cinnost == "odcitanie":
    print(prve_cislo - druhe_cislo)

elif cinnost == "nasobenie":
    print(prve_cislo * druhe_cislo)

elif cinnost == "delenie":
    if druhe_cislo == 0:
        print("Nemozno delit nulou")
    else:
        print(prve_cislo / druhe_cislo)

else:
    print("zly znak")
