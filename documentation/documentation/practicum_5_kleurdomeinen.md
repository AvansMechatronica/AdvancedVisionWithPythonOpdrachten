# Practicum 5: Kleurdomeinen

**Hoort bij:** werkcollege 6 (Kleurdomeinen). Notebook *HSV Conversie*.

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

Fotografeer een wit vel papier. Is het echt wit? Voeg de feature `BalanceWhiteAuto` toe aan `dahengFeatureList.py`. Zoek de juiste naam en het type op in de Daheng Python-handleiding (paragraaf 3.4). Vergelijk het beeld vóór en na.

### Opdracht 2: Kleurmasker (25 min)

Maak sliders voor H, S en V (minimum en maximum). Zoek de grenzen voor drie kleuren. Tel per kleur de voorwerpen met de contouren uit practicum 4.

:::{note}
Rood zit aan twee kanten van H: rond 0 en rond 179. Voor rood heb je dus twee maskers nodig die je samenvoegt.
:::

### Opdracht 3: Robuust tegen licht (15 min)

Dim de lamp of verlaag ExposureTime. Maak hetzelfde masker in BGR en in HSV. Welk kanaal verandert het meest? Welk masker blijft werken?

### Opdracht 4: Bestandsformaat (10 min)

Sla dezelfde opname op als PNG en als JPEG met kwaliteit 30 (`cv2.IMWRITE_JPEG_QUALITY`). Pas hetzelfde masker toe op beide. Waar verschillen de resultaten? Wat betekent dat voor beelden die je bewaart om later te analyseren?

## Aftekenen

Een live overlay met het aantal voorwerpen per kleur, en een logboekregel over BGR tegenover HSV bij weinig licht.
