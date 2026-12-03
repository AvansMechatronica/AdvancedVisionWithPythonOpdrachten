# Practicum 6: Edge detectie

**Hoort bij:** werkcollege 7 (Edge detectie). Notebook *Edge detectie*.

Kopieer de [practicum template](practicum_template.md) naar `practicum_6.py` en schrijf je code in `maak_sliders()` en `verwerk()`.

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

Schrijf code die Sobel-x, Sobel-y en de magnitude live naast elkaar toont. Draai de bankpas langzaam rond. Wat zie je gebeuren in het x- en het y-beeld?

:::{tip}
`cv2.Sobel()` met `cv2.CV_64F` en `dx=1, dy=0` of `dx=0, dy=1`. Magnitude met `cv2.magnitude()`. Terug naar een toonbaar beeld met `cv2.convertScaleAbs()`. Naast elkaar zetten met `np.hstack()`.
:::

### Opdracht 2: Canny (20 min)

Schrijf code met sliders voor de lage en de hoge drempel van Canny, en een slider om een Gaussian blur vooraf aan of uit te zetten. Zoek een instelling waarbij je de buitenrand van de telefoon wél krijgt, maar de tekst op het boek niet.

:::{tip}
`cv2.GaussianBlur()` en `cv2.Canny()`. Vuistregel uit het werkcollege: maak de hoge drempel twee tot drie keer de lage.
:::

### Opdracht 3: Ruis (extra, 10 min)

Zet Gain hoog. Voeg een Laplacian (of LoG: eerst blur, dan Laplacian) toe en vergelijk die met Canny. Welke houdt het beter vol?

:::{tip}
`cv2.GaussianBlur()` gevolgd door `cv2.Laplacian()` met `cv2.CV_64F`, en `cv2.convertScaleAbs()` om het resultaat te tonen.
:::

### Opdracht 4: Licht maakt randen (extra, 10 min)

Bekijk de reliëfcijfers van de bankpas of een munt van dichtbij (gebruik een spacer), onder diffuus licht en onder strijklicht. Gebruik je Canny-code uit opdracht 2. Welke randen zie je alleen met strijklicht?

:::{tip}
Tel de randpixels met `np.count_nonzero()` en zet het getal in beeld met `cv2.putText()`, zodat je de twee lichtsituaties kunt vergelijken.
:::

### Opdracht 5: Positie en hoek (30 min)

Schrijf code die de telefoon of het boek vindt, omlijnt en de draaihoek live in beeld zet.

:::{tip}
`cv2.Canny()`, daarna `cv2.dilate()` om onderbroken randen te sluiten, `cv2.findContours()`, de grootste contour met `max(contouren, key=cv2.contourArea)`, `cv2.approxPolyDP()` met `cv2.arcLength()` om 4 hoekpunten te vinden, en `cv2.minAreaRect()` voor de hoek. Tekenen met `cv2.boxPoints()` en `cv2.drawContours()`.
:::

## Check voor jezelf

Je hebt dit practicum afgerond als je dit hebt: een live overlay met het omlijnde voorwerp en de hoek in graden, en een logboekregel over je gekozen Canny-drempels.

Vergeet niet terug te blikken in je [logboek](logboek.md): heb je antwoord op je leervraag?
