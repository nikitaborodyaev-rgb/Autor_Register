kasutajad = []
salasõnad = []


def registreerimine():
    nimi = input("Sisesta kasutajanimi: ")
    if nimi in kasutajad:
        print("Kasutajanimi juba võetud")
        return
    parool = input("Sisesta parool: ")
    if len(parool) < 4:
        print("Parool on nõrk")
        return
    kasutajad.append(nimi)
    salasõnad.append(parool)
    print("Registreerimine edukas")


def autoriseerimine():
    nimi = input("Sisesta kasutajanimi: ")
    if nimi not in kasutajad:
        print("Kasutajat ei leitud")
        return
    parool = input("Sisesta parool: ")
    idx = kasutajad.index(nimi)
    if salasõnad[idx] != parool:
        print("Vale parool")
        return
    print("Sisselogimine edukas")


def muuda_andmeid():
    nimi = input("Sisesta kasutajanimi: ")
    if nimi not in kasutajad:
        print("Kasutajat ei leitud")
        return
    idx = kasutajad.index(nimi)

    uus_nimi = input("Uus nimi (ENTER — ei muuda): ")
    uus_parool = input("Uus parool (ENTER — ei muuda): ")

    if uus_nimi:
        if uus_nimi in kasutajad:
            print("Nimi juba võetud")
            return
        kasutajad[idx] = uus_nimi

    if uus_parool:
        salasõnad[idx] = uus_parool

    print("Andmed muudetud")


def unustatud_parool():
    nimi = input("Sisesta kasutajanimi: ")
    if nimi not in kasutajad:
        print("Kasutajat ei leitud")
        return
    idx = kasutajad.index(nimi)

    uus = input("Sisesta uus parool: ")
    salasõnad[idx] = uus
    print("Parool taastatud")
