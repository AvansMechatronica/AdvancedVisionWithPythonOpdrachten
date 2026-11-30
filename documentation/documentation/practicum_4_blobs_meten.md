# Practicum 4: Blobs, contouren en meten

**Hoort bij:** werkcollege 5 (Blobs en segmentatie). Notebook *Blobs/Contouren*.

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

Gebruik `cv2.findContours` en `cv2.drawContours` op het live beeld. Geef elk voorwerp een nummer en toon het aantal in beeld.

### Opdracht 2: Eigenschappen (15 min)

Toon per voorwerp in de overlay: oppervlakte (`contourArea`), omtrek (`arcLength`), zwaartepunt (via `moments`) en omschrijvende rechthoek (`boundingRect`).

### Opdracht 3: Herkennen (20 min)

Onderscheid pen, batterij, munt en sleutel met eenvoudige kenmerken:

- de verhouding lengte/breedte;
- hoe rond het voorwerp is;
- of er een gat in zit (gebruik de contourhiërarchie).

Schrijf de naam bij elk voorwerp in beeld.

### Opdracht 4: Millimeters (15 min)

Bepaal met de munt hoeveel millimeter één pixel is. Meet daarmee de lengte van de pen en de batterij en vergelijk met een liniaal. Wat gebeurt er als je de camera iets schuin zet of de hoogte verandert?

### Opdracht 5: Template matching (extra, 15 min)

Maak een uitsnede van één voorwerp, bijvoorbeeld je eigen sleutel, en zoek die live terug met `cv2.matchTemplate`. Werkt het nog als je de sleutel draait?

## Aftekenen

Een live overlay met per voorwerp de naam en de lengte in millimeters.
