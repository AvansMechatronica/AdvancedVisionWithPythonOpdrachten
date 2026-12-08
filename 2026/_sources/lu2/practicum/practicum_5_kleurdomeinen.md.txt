# Practicum 5: Kleurdomeinen

**Hoort bij:** werkcollege 6 (Kleurdomeinen). Notebook *HSV Conversie*.

Kopieer de [practicum template](practicum_template.md) naar `practicum_5.py` en schrijf je code in `maak_sliders()` en `verwerk()`.

## Leerdoelen

Na dit practicum kun je:

- de witbalans van de camera instellen;
- voorwerpen selecteren op kleur met een HSV-masker;
- laten zien waarom HSV beter tegen wisselend licht kan dan RGB;
- uitleggen waarom je beelden voor analyse als PNG opslaat.

## Opstelling en belichting

- Witte of grijze ondergrond in de fotostudio.
- Kleurpotloden, post-its, gekleurde elastiekjes, doppen van pennen.
- Diffuus en egaal frontlight, zodat glanzende voorwerpen geen glimlicht geven. In opdracht 3 dim je het licht bewust.

## Opdrachten

### Opdracht 1: Witbalans (10 min)

Bekijk een wit vel papier. Is het echt wit? Voeg de feature `BalanceWhiteAuto` toe aan `dahengFeatureList.py` en zet hem in de template aan, vóór `startStream()`. Vergelijk het beeld vóór en na.

:::{tip}
Zoek de juiste naam en het type op in de Daheng Python-handleiding (paragraaf 3.4). Een Enum-feature stel je in met een tekst, zoals `camera.GainAuto.set("Continuous")` in de voorbeeldprogramma's. De gemiddelde kleur van het witte vel meet je met `cv2.mean()`: zijn B, G en R ongeveer gelijk?
:::

### Opdracht 2: Kleurmasker (25 min)

Schrijf code met zes sliders (minimum en maximum van H, S en V) die een kleurmasker maakt. Zoek de grenzen voor drie kleuren. Tel per kleur de voorwerpen, met de contourcode uit practicum 4.

:::{tip}
`cv2.cvtColor()` met `cv2.COLOR_BGR2HSV`, `cv2.inRange()`, `cv2.bitwise_and()` om alleen de geselecteerde kleur te tonen, en `cv2.findContours()` om te tellen. H loopt in OpenCV van 0 tot 179: geef die slider maximaal 179.
:::

:::{note}
Rood zit aan twee kanten van H: rond 0 en rond 179. Voor rood maak je twee maskers en voeg je ze samen met `cv2.bitwise_or()`.
:::

### Opdracht 3: Robuust tegen licht (15 min)

Breid je code uit zodat je hetzelfde masker ook in BGR maakt. Dim de lamp of verlaag ExposureTime. Welk kanaal verandert het meest? Welk masker blijft werken?

:::{tip}
`cv2.inRange()` werkt ook direct op het BGR-beeld. Splits de kanalen met `cv2.split()` om te zien welk kanaal verandert.
:::

### Opdracht 4: Bestandsformaat (10 min)

Schrijf code die dezelfde opname opslaat als PNG en als JPEG met kwaliteit 30, beide weer inleest en hetzelfde masker toepast. Waar verschillen de resultaten? Wat betekent dat voor beelden die je bewaart om later te analyseren?

:::{tip}
`cv2.imwrite("beeld.jpg", beeld, [cv2.IMWRITE_JPEG_QUALITY, 30])`, `cv2.imread()`, en het verschil zichtbaar maken met `cv2.absdiff()` of `cv2.bitwise_xor()` op de twee maskers.
:::

## Check voor jezelf

Je hebt dit practicum afgerond als je dit hebt: een live overlay met het aantal voorwerpen per kleur, en een logboekregel over BGR tegenover HSV bij weinig licht.

Vergeet niet terug te blikken in je [logboek](logboek.md): heb je antwoord op je leervraag?
