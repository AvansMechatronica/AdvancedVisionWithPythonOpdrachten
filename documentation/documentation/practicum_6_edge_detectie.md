# Practicum 6: Edge detectie

**Hoort bij:** werkcollege 7 (Edge detectie). Notebook *Edge detectie*.

## Leerdoelen

Na dit practicum kun je:

- gradiënten in x- en y-richting live tonen en uitleggen;
- de drempels van Canny kiezen op basis van wat je in het beeld ziet;
- met randen de positie en de draaihoek van een voorwerp bepalen.

## Opstelling en belichting

- Een telefoon (scherm uit), een boek, een bankpas en een sleutel. Ook iets met reliëf, zoals de cijfers op een bankpas of een munt.
- Diffuus frontlight, en strijklicht: de lamp laag en van opzij.
- Backlight voor de buitenrand van een voorwerp.

## Opdrachten

### Opdracht 1: Richting (10 min)

Toon Sobel-x, Sobel-y en de magnitude live. Draai de bankpas langzaam rond. Wat zie je gebeuren in het x- en het y-beeld?

### Opdracht 2: Canny (20 min)

Maak sliders voor de lage en de hoge drempel van Canny, met en zonder Gaussian blur vooraf. Zoek een instelling waarbij je de buitenrand van de telefoon wél krijgt, maar de tekst op het boek niet.

### Opdracht 3: Ruis (extra, 10 min)

Zet Gain hoog. Vergelijk Laplacian (of LoG) met Canny. Welke houdt het beter vol?

### Opdracht 4: Licht maakt randen (extra, 10 min)

Fotografeer de reliëfcijfers van de bankpas of een munt van dichtbij (gebruik een spacer), onder diffuus licht en onder strijklicht. Welke randen zie je alleen met strijklicht?

### Opdracht 5: Positie en hoek (30 min)

Zoek de telefoon of het boek met Canny en contouren. Benader de vorm met `cv2.approxPolyDP` tot 4 hoekpunten en bepaal de draaihoek met `cv2.minAreaRect`. Toon de hoek live in beeld.

## Aftekenen

Een live overlay met het omlijnde voorwerp en de hoek in graden, en een logboekregel over je gekozen Canny-drempels.
