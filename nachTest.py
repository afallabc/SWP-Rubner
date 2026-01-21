#gegeben ist eine liste von temperaturne

#eine funktion welche fehlwerte aus dieser funk ausfiltert werte: zw. -60 und 60

#als rückgabe wird die bereinigte liste zurückgegeben und die anzahl der fehlwerte
# 2. funk welceh die durchschnitttemperatur der datenreihe berechnet und retournirt
# hin: so das sie auch mit leeren werten
# umgehen kann
# und ein main das dies mit sinnvollen argumenten aufruft

def filter_temperatures(temperatures):

    cleaned_temps = []
    invalid_count = 0

    for temp in temperatures:
        if isinstance(temp, (int, float)) and -60 <= temp <= 60:
            cleaned_temps.append(temp)
        else:
            invalid_count += 1

    return cleaned_temps, invalid_count

def avg_temp(temperatures):
    if temperatures:
        return sum(temperatures) / len(temperatures)

def main():
    temps = [22.5, -70, 15.0, None, 45.2, 61, -10, 'error', 30.0, -55.5]

    cleaned_temps, invalid_count = filter_temperatures(temps)
    average = avg_temp(cleaned_temps)

    print(f"Bereinigte Temperaturen: {cleaned_temps}")
    print(f"Anzahl der Fehlwerte: {invalid_count}")
    print(f"Durchschnittstemperatur: {average:.2f}°C" if average is not None else "Keine gültigen Temperaturen zum Berechnen des Durchschnitts.")


if __name__ == "__main__":
    main()