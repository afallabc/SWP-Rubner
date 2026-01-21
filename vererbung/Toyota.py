from vererbung.Fahrzeug import Fahrzeug
from vererbung.Auto import Auto
class Toyota(Auto):

    def __init__(self, farbe, modell, baujahr):
        # Call the constructor of Fahrzeug (grandparent class)
        super().__init__(farbe)
        self.marke = "Toyota"
        self.modell = modell
        self.baujahr = baujahr
    #super(Fahrzeug).marke = "Toyota"
    #super().farbe = "rot"

    def beschreibe_auto(self):
        return f"Das Auto ist ein {self.marke} und ist {self.farbe}."
    def hupen(self):
        super().hupen()
        self.geräusch = "Töööt Töööt"

def main():
    Auto = Toyota("rot")
    Auto.hupen()
    print(Auto.beschreibe_auto())

if __name__ == "__main__":
    main()


