# Practicum 1: Kennismaken met de DahengLibrary; histogram en contrast

Dit practicum heeft twee delen. In deel A leer je de Avans DahengLibrary kennen. In deel B werk je aan het eerste thema: histogram en contrast.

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

Schrijf `eerste_beeld.py`. Gebruik de functies uit [BibliotheekFuncties](https://avansmechatronica.github.io/DahengPython/documentation/BibliotheekFuncties.html):

1. Open de camera met `dahengCamera(1)` en controleer met `isOpen()` of dat gelukt is.
2. Vraag van `ExposureTime`, `Gain`, `BinningHorizontal` en `BinningVertical` het bereik (`get_range()`) en de huidige waarde (`get()`) op en print ze. Wat kan jouw camera?
3. Stel binning en ExposureTime in met `set()`. Kies waarden binnen het bereik dat je net hebt opgevraagd.
4. Start de stream met `startStream()`, haal één beeld op met `grab_frame()` en print `shape` en `dtype`. Herken je dit uit werkcollege 1?
5. Toon het beeld, sla het op als PNG en sluit af met `stopStream()` en `close()`.

Kijk tot slot in `dahengFeatureList.py`: welke features zijn er al? Hoe zou je er een toevoegen? (Dat doe je in practicum 5.)

:::{note}
Vraag altijd eerst het bereik op met `get_range()` voordat je een waarde instelt. Een MER-132 en een MER-133 hebben niet dezelfde mogelijkheden.
:::

## Deel B: histogram en contrast

### Opdracht 3: Maak opname.py af (15 min)

Begin met deze startversie. Hij toont het live beeld met sliders voor ExposureTime en Gain.

```python
from DahengAvansLibrary.dahengCameraLibrary import dahengCamera
import cv2

VENSTER = "Live"

def niets(waarde):
    pass

def main():
    camera = dahengCamera(1)
    if not camera.isOpen():
        print("Geen camera gevonden.")
        return

    camera.BinningHorizontal.set(2)   # controleer eerst met get_range()
    camera.BinningVertical.set(2)
    camera.startStream()

    cv2.namedWindow(VENSTER)
    exp = camera.ExposureTime.get_range()
    gain = camera.Gain.get_range()
    cv2.createTrackbar("ExposureTime", VENSTER, int(camera.ExposureTime.get()), int(exp["max"]), niets)
    cv2.createTrackbar("Gain", VENSTER, int(camera.Gain.get()), int(gain["max"]), niets)

    while True:
        camera.ExposureTime.set(float(max(cv2.getTrackbarPos("ExposureTime", VENSTER), exp["min"])))
        camera.Gain.set(float(cv2.getTrackbarPos("Gain", VENSTER)))

        beeld = camera.grab_frame()
        if beeld is None:
            break
        cv2.imshow(VENSTER, beeld)

        # TODO 1: toon een live histogram in een tweede venster (cv2.calcHist)

        toets = cv2.waitKey(1) & 0xFF
        # TODO 2: toets 's' slaat een PNG op met volgnummer en ExposureTime in de naam
        if toets == ord("q"):
            break

    camera.stopStream()
    camera.close()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
```

Vul de twee TODO's in. Dit script gebruik je in alle volgende practica.

### Opdracht 4: Belichtingsreeks (10 min)

Maak vijf opnames van dezelfde scène met oplopende ExposureTime. Zet ze met hun histogram naast elkaar.

- Waar zie je *clipping*: een piek tegen 0 of tegen 255?
- Bereik je met Gain hetzelfde? Zoom in en vergelijk de ruis.

### Opdracht 5: Drempel (10 min)

Scheid de munten en de bankpas van de achtergrond. Gebruik eerst een vaste drempel met een slider, daarna Otsu. Verplaats nu de lamp. Welke methode blijft werken?

### Opdracht 6: Achteraf corrigeren (extra, 15 min)

Neem je te donkere opname en verbeter hem met gamma-correctie en met `cv2.equalizeHist`. Vergelijk het resultaat met de opname die wél goed belicht was. Wat kan software niet meer terughalen?

## Aftekenen

- `eerste_beeld.py` print de bereiken van de features en slaat een beeld op.
- `opname.py` werkt live met histogram.
- De belichtingsreeks met histogrammen.
- Je logboekregel bij opdracht 5.
