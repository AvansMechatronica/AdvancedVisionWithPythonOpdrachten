# Python 1 - Opdracht 2: hoe snel gaat licht in glas?
# Reader H2: brekingsindex n = c / v, dus v = c / n

c = 299_792  # lichtsnelheid in vacuum, in km/s

n_water = 1.33
n_acryl = 1.49
n_glas = 1.50

v_water = c / n_water
v_acryl = c / n_acryl
v_glas = c / n_glas

print(f"Licht in water: {v_water:.0f} km/s")
print(f"Licht in acryl: {v_acryl:.0f} km/s")
print(f"Licht in glas:  {v_glas:.0f} km/s")

# Hoeveel procent langzamer dan in vacuum?
procent = (1 - v_glas / c) * 100
print(f"In glas gaat licht {procent:.1f}% langzamer dan in vacuum")
