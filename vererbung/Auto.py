from vererbung import Fahrzeug
class Auto(Fahrzeug):
    geräusch = "Hup Hup"
    farbe = ""
    def __init__(self, farbe):
        self.farbe = farbe

    def beschreibe_auto(self):
        return f"Das Auto ist {self.farbe}."
    def hupen(self):
        print(f"das auto macht {self.geräusch}")