# This is a sample Python script.a

# Press Umschalt+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# Aufgabe Programmiere Lottoziehung als Methode:
#random.getrand()
# Algorithmus zum Zufallszahlenziehen muss so programmiert sein, dass keine
#Zufallszahl zweimal gezogen werden kann.
#Das heisst, wenn Sie alle 45 Zahlen ziehen m¨ussten, W¨urden Sie den
#Zufallszahlengenerator nur 45 mal benutzen d¨urfen.
# Ziehe die sechs Zahlen und gib Sie am Bildschirm aus
# Aufgabe Programmier Lottoziehung Statistik als Methode:
# Mach 1000 Ziehungen
# Erstelle Dictionary f¨ur Statistik, wie oft welche Zahl gezogen wurde
# Ruf die Statistikmethode nach jede Ziehung auf und inkrementiere den Z¨ahler

import random


def getRand():
    """
    Zieht 6 Lottozahlen aus 45 möglichen Zahlen ohne Wiederholung.
    Verwendet den Fisher-Yates Shuffle Algorithmus.

    Returns:
        list: Liste mit 6 gezogenen Lottozahlen (sortiert)
    """
    # Array mit Zahlen 1-45 erstellen
    zahlen = list(range(1, 46))
    gezogene_zahlen = []

    # 6 Zahlen ziehen
    for i in range(6):
        # Verfügbarer Bereich wird bei jeder Ziehung kleiner
        verfuegbare_positionen = len(zahlen) - i

        # Zufällige Position im verfügbaren Bereich wählen
        zufalls_index = random.randint(0, verfuegbare_positionen - 1)

        # Gezogene Zahl speichern
        gezogene_zahlen.append(zahlen[zufalls_index])

        # Gezogene Zahl mit der letzten verfügbaren Position tauschen
        zahlen[zufalls_index], zahlen[verfuegbare_positionen - 1] = \
            zahlen[verfuegbare_positionen - 1], zahlen[zufalls_index]

    # Zahlen sortiert zurückgeben
    return sorted(gezogene_zahlen)


def updateStatistik(gezogene_zahlen, statistik):
    """
    Aktualisiert die Statistik mit den neu gezogenen Zahlen.

    Args:
        gezogene_zahlen (list): Liste der gezogenen Zahlen
        statistik (dict): Dictionary mit der aktuellen Statistik
    """
    for zahl in gezogene_zahlen:
        if zahl in statistik:
            statistik[zahl] += 1
        else:
            statistik[zahl] = 1


def getStat():
    """
    Führt 1000 Lottoziehungen durch und erstellt eine Statistik.
    Zeigt die Häufigkeit jeder gezogenen Zahl an.
    """
    statistik = {}

    print("Führe 1000 Lottoziehungen durch...")
    print("-" * 50)

    # 1000 Ziehungen durchführen
    for ziehung_nr in range(1, 1001):
        # Eine Ziehung durchführen
        gezogene_zahlen = getRand()

        # Statistik aktualisieren
        updateStatistik(gezogene_zahlen, statistik)

        # Fortschritt anzeigen (jede 100. Ziehung)
        if ziehung_nr % 100 == 0:
            print(f"Ziehung {ziehung_nr} abgeschlossen")

    print("\n" + "=" * 60)
    print("STATISTIK NACH 1000 ZIEHUNGEN")
    print("=" * 60)

    # Statistik sortiert nach Zahlen ausgeben
    for zahl in range(1, 46):
        if zahl in statistik:
            haeufigkeit = statistik[zahl]
            prozent = (haeufigkeit / 6000) * 100  # 1000 Ziehungen * 6 Zahlen = 6000 mögliche Treffer
            print(f"Zahl {zahl:2d}: {haeufigkeit:3d} mal gezogen ({prozent:5.2f}%)")
        else:
            print(f"Zahl {zahl:2d}: {0:3d} mal gezogen ({0:5.2f}%)")

    # Zusätzliche Statistiken
    print("\n" + "-" * 40)
    print("ZUSÄTZLICHE STATISTIKEN:")
    print("-" * 40)

    if statistik:
        haeufigste_zahl = max(statistik, key=statistik.get)
        seltenste_zahl = min(statistik, key=statistik.get)

        print(f"Häufigste Zahl: {haeufigste_zahl} ({statistik[haeufigste_zahl]} mal)")
        print(f"Seltenste Zahl: {seltenste_zahl} ({statistik[seltenste_zahl]} mal)")
        print(f"Durchschnitt: {sum(statistik.values()) / len(statistik):.2f} Ziehungen pro Zahl")


def main():
    """
    Hauptfunktion des Programms.
    Demonstriert einzelne Ziehung und führt Statistik durch.
    """
    print("=" * 60)
    print("LOTTOZIEHUNGS-SIMULATOR")
    print("=" * 60)

    # Einzelne Ziehung demonstrieren
    print("\n1. EINZELNE ZIEHUNG:")
    print("-" * 30)
    gezogene_zahlen = getRand()
    print(f"Gezogene Zahlen: {gezogene_zahlen}")

    # Benutzer fragen, ob Statistik erstellt werden soll
    print("\n2. STATISTIK:")
    print("-" * 30)
    antwort = input("Möchten Sie eine Statistik über 1000 Ziehungen erstellen? (j/n): ")

    if antwort.lower() in ['j', 'ja', 'y', 'yes']:
        getStat()
    else:
        print("Statistik übersprungen.")

    print("\nProgramm beendet.")


# Programm starten, wenn Datei direkt ausgeführt wird
if __name__ == "__main__":
    main()