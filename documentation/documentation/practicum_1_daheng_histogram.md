# Practicum 1: Kennismaken met de DahengLibrary; histogram en contrast

Dit practicum heeft twee delen. In deel A leer je de Avans DahengLibrary kennen door zelf een klein script te schrijven. In deel B werk je met de [practicum template](practicum_template.md) aan het eerste thema: histogram en contrast.

**Hoort bij:** werkcollege 1 (Python en OpenCV) en werkcollege 2 (Histogram en contrast). Notebooks *Introductie demonstratie OpenCV* en *Gamma Correctie*.

## Leerdoelen

Na dit practicum kun je:

- met de DahengLibrary een camera openen, de stream starten, beelden ophalen, instellingen (features) opvragen en wijzigen, en de camera netjes afsluiten;
- in het histogram zien wat ExposureTime en Gain doen;
- uitleggen waarom goed belichten beter werkt dan achteraf corrigeren.

## Opstelling en belichting

- Camera (MER-132 of MER-133) op het statief in de fotostudio, met een lens naar keuze.
- Op tafel een vel wit en een vel zwart papier met een bankpas, een paar munten en een pen.
- Diffuus frontlight. In opdracht 4 en 5 verander je de belichting bewust.

## Deel A: de DahengLibrary

### Opdracht 1: Camera aan de praat (5 min)

Sluit de camera aan en draai `DahengStreamExample.py`. Stel scherp. Noteer in je logboek welk type camera jullie hebben gekregen (zie het typeplaatje).

### Opdracht 2: Eerste eigen script (20 min)

Schrijf zelf het script `eerste_beeld.py` dat:

1. de camera opent en controleert of dat gelukt is;
2. van `ExposureTime`, `Gain`, `BinningHorizontal` en `BinningVertical` het bereik en de huidige waarde print. Wat kan jouw camera?
3. binning en ExposureTime instelt op een waarde binnen dat bereik;
4. de stream start, één beeld ophaalt en de `shape` en het `dtype` van dat beeld print. Herken je dit uit werkcollege 1?
5. het beeld toont, opslaat als PNG en de camera netjes afsluit.

Kijk daarna in `dahengFeatureList.py`: welke features zijn er al? Hoe zou je er een toevoegen? (Dat doe je in practicum 5.)

:::{tip}
DahengLibrary (zie [BibliotheekFuncties](https://avansmechatronica.github.io/DahengPython/documentation/BibliotheekFuncties.html)): `dahengCamera(1)`, `isOpen()`, `camera.<feature>.get_range()`, `camera.<feature>.get()`, `camera.<feature>.set()`, `startStream()`, `grab_frame()`, `stopStream()`, `close()`.

OpenCV: `cv2.imshow()`, `cv2.waitKey()`, `cv2.imwrite()`, `cv2.destroyAllWindows()`.
:::

:::{note}
Vraag altijd eerst het bereik op met `get_range()` voordat je een waarde instelt. Een MER-132 en een MER-133 hebben niet dezelfde mogelijkheden.
:::

## Deel B: histogram en contrast

Kopieer de [practicum template](practicum_template.md) naar `practicum_1.py`. Alle opdrachten hieronder schrijf je in `maak_sliders()` en `verwerk()`.

### Opdracht 3: Live histogram (15 min)

Schrijf code die naast het live beeld een histogram van de grijswaarden toont, dat meebeweegt als je ExposureTime of Gain verandert.

:::{tip}
`cv2.cvtColor()` met `cv2.COLOR_BGR2GRAY`, `cv2.calcHist()`, `cv2.normalize()`, en `cv2.line()` of `cv2.rectangle()` om de staven te tekenen op een leeg beeld (`np.zeros()`). Toon het met `cv2.imshow("Histogram", ...)`.
:::

### Opdracht 4: Belichtingsreeks (10 min)

Sla met **s** vijf opnames op van dezelfde scène, met oplopende ExposureTime. Zet ze met hun histogram naast elkaar.

- Waar zie je *clipping*: een piek tegen 0 of tegen 255?
- Bereik je met Gain hetzelfde? Zoom in en vergelijk de ruis.

:::{tip}
Wil je het aantal geclipte pixels als getal zien? Gebruik `np.count_nonzero(grijs == 255)` en zet het in beeld met `cv2.putText()`.
:::

### Opdracht 5: Drempel (10 min)

Schrijf code die de munten en de bankpas scheidt van de achtergrond. Maak eerst een vaste drempel met een slider, en daarna een versie met Otsu. Verplaats de lamp. Welke methode blijft werken?

:::{tip}
`cv2.createTrackbar()` voor de slider, `cv2.threshold()` met `cv2.THRESH_BINARY`, en voor Otsu `cv2.threshold()` met `cv2.THRESH_BINARY + cv2.THRESH_OTSU`. De tweede returnwaarde geeft de drempel die Otsu kiest.
:::

### Opdracht 6: Achteraf corrigeren (extra, 15 min)

Schrijf code die een te donkere opname verbetert met gamma-correctie en met histogram-egalisatie. Vergelijk het resultaat met de opname die wél goed belicht was. Wat kan software niet meer terughalen?

:::{tip}
Gamma met een opzoektabel: `np.array([...], dtype=np.uint8)` en `cv2.LUT()`. Egalisatie: `cv2.equalizeHist()`. Een opgeslagen opname lees je in met `cv2.imread()`.
:::

## Check voor jezelf

Je hebt dit practicum afgerond als je dit hebt:

- `eerste_beeld.py` print de bereiken van de features en slaat een beeld op.
- `practicum_1.py` toont live het histogram en de drempel.
- De belichtingsreeks met histogrammen.
- Je logboekregel bij opdracht 5.

Vergeet niet terug te blikken in je [logboek](logboek.md): heb je antwoord op je leervraag?
