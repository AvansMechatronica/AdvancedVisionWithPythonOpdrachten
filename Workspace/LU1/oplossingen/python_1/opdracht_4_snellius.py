# Python 1 - Opdracht 4: de wet van Snellius
# n1 * sin(hoek1) = n2 * sin(hoek2)
# dus hoek2 = asin(n1 * sin(hoek1) / n2)
import math

n1 = float(input("Brekingsindex medium 1 (lucht = 1.0): "))
n2 = float(input("Brekingsindex medium 2 (glas = 1.5): "))
hoek1 = float(input("Invalshoek in graden: "))

# math.sin en math.asin rekenen in radialen, niet in graden
hoek1_rad = math.radians(hoek1)
hoek2_rad = math.asin(n1 * math.sin(hoek1_rad) / n2)
hoek2 = math.degrees(hoek2_rad)

print(f"Invalshoek {hoek1:.1f} graden geeft een brekingshoek van {hoek2:.1f} graden")
