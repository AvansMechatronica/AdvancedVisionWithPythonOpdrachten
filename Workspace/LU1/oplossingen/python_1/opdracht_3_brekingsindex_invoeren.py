# Python 1 - Opdracht 3: de gebruiker kiest het materiaal
# input() geeft altijd tekst terug; float() maakt er een getal van.

c = 299_792  # km/s

materiaal = input("Welk materiaal? ")
n = float(input(f"Brekingsindex van {materiaal}: "))

v = c / n
print(f"In {materiaal} gaat licht {v:.0f} km/s")
