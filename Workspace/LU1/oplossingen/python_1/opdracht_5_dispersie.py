# Python 1 - Opdracht 5 (uitdaging): dispersie
# Blauw licht wordt sterker gebroken dan rood licht (reader H2).
# Dit is de oorzaak van chromatische aberratie in een lens (reader H3).
import math

n_lucht = 1.0
n_blauw = 1.53  # glas voor blauw licht
n_rood = 1.51   # glas voor rood licht
hoek1 = 30.0    # invalshoek in graden

sin1 = n_lucht * math.sin(math.radians(hoek1))
hoek_blauw = math.degrees(math.asin(sin1 / n_blauw))
hoek_rood = math.degrees(math.asin(sin1 / n_rood))

print(f"Blauw: {hoek_blauw:.2f} graden")
print(f"Rood:  {hoek_rood:.2f} graden")
print(f"Verschil: {hoek_rood - hoek_blauw:.2f} graden")
