
class Person:
    def __init__(self, name, geschlecht):
        self.name = name
        self.geschlecht = geschlecht

class Mitarbeiter(Person):
    def __init__(self, name, geschlecht, abteilung):
        super().__init__(name, geschlecht)
        self.abteilung = abteilung


class Abteilungsleiter(Mitarbeiter):
    def __init__(self, name, geschlecht, abteilung):
        super().__init__(name, geschlecht, abteilung)

class Abteilung:
    def __init__(self, name):
        self.name = name
        self.mitarbeiter = []
        self.abteilungsleiter = None

    def add_mitarbeiter(self, mitarbeiter):
        self.mitarbeiter.append(mitarbeiter)

    def set_abteilungsleiter(self, abteilungsleiter):
        self.abteilungsleiter = abteilungsleiter

class Firma:
    def __init__(self, name):
        self.name = name
        self.abteilungen = []

    def add_abteilung(self, abteilung):
        self.abteilungen.append(abteilung)

    def mitarbeiter_anzahl(self):
        return sum(len(abt.mitarbeiter) for abt in self.abteilungen)

    def abteilungsleiter_anzahl(self):
        return sum(1 for abt in self.abteilungen if abt.abteilungsleiter)

    def abteilungen_anzahl(self):
        return len(self.abteilungen)

    def größte_abteilung(self):
        return max(self.abteilungen, key=lambda abt: len(abt.mitarbeiter), default=None)

    def geschlechter_prozent(self):
        gesamt = sum(len(abt.mitarbeiter) for abt in self.abteilungen)
        frauen = sum(1 for abt in self.abteilungen for mit in abt.mitarbeiter if mit.geschlecht == "weiblich")
        männer = gesamt - frauen
        return {"Frauen": frauen / gesamt * 100, "Männer": männer / gesamt * 100} if gesamt > 0 else {"Frauen": 0, "Männer": 0}


def main():
    firma = Firma("TechCorp")

    # Abteilungen erstellen
    entwicklung = Abteilung("Entwicklung")
    marketing = Abteilung("Marketing")

    # Mitarbeiter hinzufügen
    entwicklung.add_mitarbeiter(Mitarbeiter("Anna", "weiblich", entwicklung))
    entwicklung.add_mitarbeiter(Mitarbeiter("Ben", "männlich", entwicklung))
    marketing.add_mitarbeiter(Mitarbeiter("Clara", "weiblich", marketing))

    # Abteilungsleiter setzen
    entwicklung.set_abteilungsleiter(Abteilungsleiter("Max", "männlich", entwicklung))
    marketing.set_abteilungsleiter(Abteilungsleiter("Eva", "weiblich", marketing))

    # Abteilungen zur Firma hinzufügen
    firma.add_abteilung(entwicklung)
    firma.add_abteilung(marketing)

    # Ergebnisse ausgeben
    print(f"Anzahl der Mitarbeiter: {firma.mitarbeiter_anzahl()}")
    print(f"Anzahl der Abteilungsleiter: {firma.abteilungsleiter_anzahl()}")
    print(f"Anzahl der Abteilungen: {firma.abteilungen_anzahl()}")
    größte_abt = firma.größte_abteilung()
    print(f"Größte Abteilung: {größte_abt.name if größte_abt else 'Keine'}")
    print(f"Geschlechterverteilung: {firma.geschlechter_prozent()}")

if __name__ == "__main__":
    main()