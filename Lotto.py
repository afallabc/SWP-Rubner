import random
import numpy as np


def getRand():
    """
    Zieht 6 Lottozahlen aus 45 möglichen Zahlen ohne Wiederholung.
    Verwendet den Fisher-Yates Shuffle Algorithmus mit NumPy Array.

    Returns:
        list: Liste mit 6 gezogenen Lottozahlen (sortiert)
    """
    # NumPy Array mit Zahlen 1-45 erstellen (deutlich schneller als Liste)
    zahlen = np.arange(1, 46, dtype=np.int32)
    gezogene_zahlen = np.empty(6, dtype=np.int32)

    # 6 Zahlen ziehen
    for i in range(6):
        # Verfügbarer Bereich wird bei jeder Ziehung kleiner
        verfuegbare_positionen = len(zahlen) - i

        # Zufällige Position im verfügbaren Bereich wählen
        zufalls_index = random.randint(0, verfuegbare_positionen - 1)

        # Gezogene Zahl speichern
        gezogene_zahlen[i] = zahlen[zufalls_index]

        # Gezogene Zahl mit der letzten verfügbaren Position tauschen
        zahlen[zufalls_index], zahlen[verfuegbare_positionen - 1] = \
            zahlen[verfuegbare_positionen - 1], zahlen[zufalls_index]

    # Zahlen sortiert zurückgeben (NumPy sort ist schneller)
    gezogene_zahlen.sort()
    return gezogene_zahlen.tolist()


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
    Verwendet NumPy Arrays für bessere Performance.
    """
    # NumPy Array für Statistik (Index entspricht Zahl-1, Wert ist Häufigkeit)
    statistik_array = np.zeros(45, dtype=np.int32)

    print("Führe 1000 Lottoziehungen durch...")
    print("-" * 50)

    # 1000 Ziehungen durchführen
    for ziehung_nr in range(1, 1001):
        # Eine Ziehung durchführen
        gezogene_zahlen = getRand()

        # Statistik aktualisieren (NumPy Array-Zugriff ist schneller)
        for zahl in gezogene_zahlen:
            statistik_array[zahl - 1] += 1  # Index = Zahl - 1

        # Fortschritt anzeigen (jede 100. Ziehung)
        if ziehung_nr % 100 == 0:
            print(f"Ziehung {ziehung_nr} abgeschlossen")

    print("\n" + "=" * 60)
    print("STATISTIK NACH 1000 ZIEHUNGEN")
    print("=" * 60)

    # Statistik ausgeben
    for zahl in range(1, 46):
        haeufigkeit = statistik_array[zahl - 1]
        prozent = (haeufigkeit / 6000) * 100  # 1000 Ziehungen * 6 Zahlen = 6000 mögliche Treffer
        print(f"Zahl {zahl:2d}: {haeufigkeit:3d} mal gezogen ({prozent:5.2f}%)")

    # Zusätzliche Statistiken mit NumPy-Funktionen (sehr schnell)
    print("\n" + "-" * 40)
    print("ZUSÄTZLICHE STATISTIKEN:")
    print("-" * 40)

    # NumPy Funktionen für min/max/mean sind optimiert
    max_index = np.argmax(statistik_array)
    min_index = np.argmin(statistik_array)

    haeufigste_zahl = max_index + 1
    seltenste_zahl = min_index + 1

    print(f"Häufigste Zahl: {haeufigste_zahl} ({statistik_array[max_index]} mal)")
    print(f"Seltenste Zahl: {seltenste_zahl} ({statistik_array[min_index]} mal)")
    print(f"Durchschnitt: {np.mean(statistik_array):.2f} Ziehungen pro Zahl")
    print(f"Standardabweichung: {np.std(statistik_array):.2f}")
    print(f"Gesamte Ziehungen: {np.sum(statistik_array)}")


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