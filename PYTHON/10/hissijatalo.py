class Hissi:
    def __init__(self, alin, ylin):
        self.alin = alin
        self.ylin = ylin
        self.nykyinen = alin

    def kerros_ylos(self):
        if self.nykyinen < self.ylin:
            self.nykyinen += 1
            print("Hissi on kerroksessa", self.nykyinen)

    def kerros_alas(self):
        if self.nykyinen > self.alin:
            self.nykyinen -= 1
            print("Hissi on kerroksessa", self.nykyinen)

    def siirry_kerrokseen(self, kohde):
        while self.nykyinen < kohde:
            self.kerros_ylos()
        while self.nykyinen > kohde:
            self.kerros_alas()



class Talo:
    def __init__(self, alin, ylin, hissien_lkm):
        self.hissit = []
        for i in range(hissien_lkm):
            self.hissit.append(Hissi(alin, ylin))

    def aja_hissia(self, numero, kohde):
        self.hissit[numero].siirry_kerrokseen(kohde)

    def palohalytys(self):
        for hissi in self.hissit:
            hissi.siirry_kerrokseen(hissi.alin)


# PÄÄOHJELMA

h = Hissi(1, 10)
h.siirry_kerrokseen(5)
h.siirry_kerrokeseen = h.siirry_kerrokseen  
h.siirry_kerrokseen(1)

talo = Talo(1, 10, 3)
talo.aja_hissia(0, 7)
talo.aja_hissia(1, 4)
talo.aja_hissia(2, 9)
talo.palohalytys()
