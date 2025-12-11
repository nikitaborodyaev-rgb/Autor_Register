from Moodul import *
while True:
    print("1 – Registreerimine")
    print("2 – Autoriseerimine")
    print("3 – Nime/parooli muutmine")
    print("4 – Unustatud parool")
    print("5 – Lõpetamine")

    valik = input("Valik: ")

    if valik == "1":
        registreerimine()
    elif valik == "2":
        autoriseerimine()
    elif valik == "3":
        muuda_andmeid()
    elif valik == "4":
        unustatud_parool()
    elif valik == "5":
        break
    else:
        print("Vale valik")