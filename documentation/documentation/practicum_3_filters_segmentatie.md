# Practicum 3: Filters en segmentatie

**Hoort bij:** werkcollege 4 (Filters en convolutie) en het segmentatiedeel van werkcollege 5 (Blobs en segmentatie). Notebooks *Filters* en *Segmentation Watershed*.

## Leerdoelen

Na dit practicum kun je:

- ruis onderdrukken met mean-, Gaussian- en mediaanfilter, en kiezen welke past;
- uitleggen hoe een filter vóór de drempel het resultaat beïnvloedt;
- voorwerpen die elkaar raken toch apart krijgen met watershed.

## Opstelling en belichting

- Munten die elkaar raken, op een tafelblad met houtnerf of op een stuk stof. Een pen en een sleutel op dezelfde ondergrond.
- Diffuus frontlight als basis.
- Voor opdracht 1 maak je bewust ruis: hoge Gain en korte ExposureTime.
- Gericht licht van opzij geeft glimlichten op de munten. Dat gebruik je in opdracht 3.

## Opdrachten

### Opdracht 1: Ruis en filters (15 min)

Maak een ruizig beeld met hoge Gain. Pas een mean-, Gaussian- en mediaanfilter toe met kernel 3, 7 en 15. Zoom in op de rand van de pen. Welk filter haalt de ruis weg en houdt de rand scherp?

### Opdracht 2: Filter vóór de drempel (15 min)

Maak een binair beeld van de munten op de houten ondergrond, zonder en met filter. Tel de losse vlekjes met `cv2.connectedComponents`. Wat doet het filter met dat aantal?

### Opdracht 3: Aanliggende munten (25 min)

Na de drempel zijn de munten één grote vlek. Scheid ze met watershed via de *distance transform*, zoals in het notebook. Wat gebeurt er met glimlichten op de munten?

### Opdracht 4: K-means (extra, 15 min)

Segmenteer de scène met K-means voor K = 2, 3 en 4. Wanneer vindt K-means de voorwerpen, en wanneer de schaduwen?

### Opdracht 5: Kies je keten (5 min)

Schrijf in je logboek welk filter, welke kernel en welke segmentatie je voor deze scène kiest, en waarom.

## Aftekenen

Gescheiden munten in een overlay, met je gekozen keten in het logboek.
