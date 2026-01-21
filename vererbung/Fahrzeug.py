class Fahrzeug:
    marke = ""
    Name = ""
    baujahr = 0

    def __init__(self, marke, modell, baujahr):
        self.marke = marke
        self.modell = modell
        self.baujahr = baujahr

    def sound(self):
        return "krrrr"

    def stoppen(self):
        return f"{self.marke} {self.modell} stoppt."