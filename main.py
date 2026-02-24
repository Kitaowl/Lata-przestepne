def czy_przestepny(rok):
    if rok < 1582: return False
    return (rok % 4 == 0 and rok % 100 != 0) or (rok % 400 == 0)

def dni_w_miesiacu(rok, miesiac):
    if miesiac < 1 or miesiac > 12:
        return None

    dni = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    if miesiac == 2 and czy_przestepny(rok):
        return 29
    return dni[miesiac - 1]

def dzien_w_roku(rok, miesiac, dzien):
    max_dni_w_tym_miesiacu = dni_w_miesiacu(rok, miesiac)

    if max_dni_w_tym_miesiacu is None or dzien < 1 or dzien > max_dni_w_tym_miesiacu:
        return None
    
    suma = 0

    for m in range(1, miesiac):
        suma += dni_w_miesiacu(rok, m)
    
    return suma + dzien

def ile_dni_do_konca_roku(rok, miesiac, dzien):
    aktualny = dzien_w_roku(rok, miesiac, dzien)
    if aktualny is None: return None
    
    caly_rok = 366 if czy_przestepny(rok) else 365
    return caly_rok - aktualny

print("Dzień w roku (2000-12-31):", dzien_w_roku(2000, 12, 31))
print("Ile dni do końca roku od dziś?", ile_dni_do_konca_roku(2024, 2, 24))