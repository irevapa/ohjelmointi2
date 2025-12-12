import random

class Auto:
    def __init__(self, rekisteritunnus, huippunopeus):
        self.rekisteritunnus = rekisteritunnus
        self.huippunopeus = huippunopeus
        self.nopeus = 0
        self.kuljettu_matka = 0

    def kiihdyta(self, nopeuden_muutos):
        self.nopeus += nopeuden_muutos

        if self.nopeus > self.huippunopeus:
            self.nopeus = self.huippunopeus
        elif self.nopeus < 0:
            self.nopeus = 0

    def kulje(self, tunnit):
        self.kuljettu_matka += self.nopeus * tunnit



auto = Auto("ABC-123", 142)

print("Auton ominaisuudet:")
print(f"Rekisteritunnus: {auto.rekisteritunnus}")
print(f"Huippunopeus: {auto.huippunopeus} km/h")
print(f"Nopeus: {auto.nopeus} km/h")
print(f"Kuljettu matka: {auto.kuljettu_matka} km\n")

auto.kiihdyta(30)
auto.kiihdyta(70)
auto.kiihdyta(50)

print(f"Nopeus kiihdytysten jälkeen: {auto.nopeus} km/h")

auto.kiihdyta(-200)
print(f"Nopeus hätäjarrutuksen jälkeen: {auto.nopeus} km/h\n")



autot = []

for i in range(10):
    huippunopeus = random.randint(100, 200)
    rekisteri = f"ABC-{i+1}"
    autot.append(Auto(rekisteri, huippunopeus))

kilpailu_kaynnissa = True

while kilpailu_kaynnissa:
    for auto in autot:
        muutos = random.randint(-10, 15)
        auto.kiihdyta(muutos)
        auto.kulje(1)

        if auto.kuljettu_matka >= 10000:
            kilpailu_kaynnissa = False
            break



print("\nKilpailun tulokset:\n")
print(f"{'Rekisteri':<10}{'Huippunopeus':<15}{'Nopeus':<10}{'Matka (km)':<12}")
print("-" * 50)

for auto in autot:
    print(f"{auto.rekisteritunnus:<10}"
          f"{auto.huippunopeus:<15}"
          f"{auto.nopeus:<10}"
          f"{auto.kuljettu_matka:<12.1f}")
