sahkoauto = Sahkoauto("ABC-15", 180, 52.5)
bensaauto = Polttomoottoriauto("ACD-123", 165, 32.3)

sahkoauto.aseta_nopeus(150)
bensaauto.aseta_nopeus(120)

sahkoauto.kulje(3)
bensaauto.kulje(3)

print(f"Sähköauto {sahkoauto.rekisteritunnus}: matkamittarilukema {sahkoauto.matkamittari} km")
print(f"Polttomoottoriauto {bensaauto.rekisteritunnus}: matkamittarilukema {bensaauto.matkamittari} km")
