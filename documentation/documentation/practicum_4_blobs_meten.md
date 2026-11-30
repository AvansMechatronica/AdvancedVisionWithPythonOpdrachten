# Practicum 4: Blobs, contouren en meten

**Hoort bij:** werkcollege 5 (Blobs en segmentatie). Notebook *Blobs/Contouren*.

Kopieer de [practicum template](practicum_template.md) naar `practicum_4.py` en schrijf je code in `maak_sliders()` en `verwerk()`.

## Leerdoelen

Na dit practicum kun je:

- voorwerpen in een live camerabeeld tellen met contouren;
- per voorwerp oppervlakte, omtrek, zwaartepunt en omschrijvende rechthoek bepalen;
- voorwerpen herkennen aan eenvoudige vormkenmerken;
- pixels omrekenen naar millimeters.

## Opstelling en belichting

- Backlight: scherpe silhouetten maken contouren betrouwbaar. Frontlight gebruik je alleen in opdracht 5.
- Camera zo recht mogelijk boven de tafel. Een waterpas-app op je telefoon helpt.
- Voorwerpen: pen, sleutel, USB-stick, batterij, paperclip, en een munt van 2 euro (25,75 mm) als maatstaf.

## Opdrachten

### Opdracht 1: Tellen (10 min)

Schrijf code die de voorwerpen in het live beeld vindt, hun omtrek tekent, elk voorwerp een nummer geeft en het aantal in beeld zet. Negeer kleine vlekjes met een slider voor de minimale oppervlakte.

:::{tip}
`cv2.threshold()` met `cv2.THRESH_BINARY_INV`, `cv2.findContours()` met `cv2.RETR_EXTERNAL`, `cv2.contourArea()`, `cv2.drawContours()` en `cv2.putText()`.
:::

### Opdracht 2: Eigenschappen (15 min)

Breid je code uit: toon per voorwerp de oppervlakte, de omtrek, het zwaartepunt en de omschrijvende rechthoek.

:::{tip}
`cv2.contourArea()`, `cv2.arcLength()`, `cv2.moments()` (zwaartepunt: `cx = M["m10"] / M["m00"]`, `cy = M["m01"] / M["m00"]`), `cv2.boundingRect()`, `cv2.rectangle()` en `cv2.circle()`.
:::

### Opdracht 3: Herkennen (20 min)

Schrijf code die pen, batterij, munt en sleutel onderscheidt met eenvoudige kenmerken en de naam bij elk voorwerp zet:

- de verhouding lengte/breedte;
- hoe rond het voorwerp is;
- of er een gat in zit.

:::{tip}
Lengte en breedte van een gedraaid voorwerp: `cv2.minAreaRect()`. Rondheid: `4 * np.pi * oppervlakte / omtrek**2` (1 is een perfecte cirkel). Gaten vind je met `cv2.findContours()` en `cv2.RETR_CCOMP`: een contour met een ouder in `hierarchy` is een gat.
:::

### Opdracht 4: Millimeters (15 min)

Schrijf code die met de munt bepaalt hoeveel millimeter één pixel is, en daarmee de lengte van de pen en de batterij in millimeters in beeld zet. Vergelijk met een liniaal. Wat gebeurt er als je de camera iets schuin zet of de hoogte verandert?

:::{tip}
De diameter van de munt in pixels met `cv2.minEnclosingCircle()`. Dan `mm_per_pixel = 25.75 / diameter_pixels`. De lengte van een voorwerp uit `cv2.minAreaRect()`.
:::

### Opdracht 5: Template matching (extra, 15 min)

Schrijf code die één voorwerp, bijvoorbeeld je eigen sleutel, live terugvindt in het beeld. Maak eerst een uitsnede van de sleutel en sla die op. Werkt het nog als je de sleutel draait?

:::{tip}
Een uitsnede maken met NumPy-slicing en `cv2.imwrite()`, later inlezen met `cv2.imread()`. Zoeken met `cv2.matchTemplate()` en `cv2.TM_CCOEFF_NORMED`, de beste plek met `cv2.minMaxLoc()`.
:::

## Check voor jezelf

Je hebt dit practicum afgerond als je dit hebt: een live overlay met per voorwerp de naam en de lengte in millimeters.

Vergeet niet terug te blikken in je [logboek](logboek.md): heb je antwoord op je leervraag?
