# Practicum opdrachten

In de werkcolleges leer je een techniek in Colab, met testbeelden. In het practicum pas je dezelfde techniek toe op **eigen camerabeelden**: een Daheng-camera op een statief, in een kleine fotostudio, met front- en backlight. Het werkcollege laat zien *wat* een techniek doet. Het practicum laat zien *wanneer* hij werkt en wanneer niet.

## Voorbereiding: vóór practicum 1

De software moet geïnstalleerd zijn **voordat practicum 1 begint**. Tijdens het practicum is daar geen tijd voor. Installeer op je **eigen laptop**, ook als je met een medestudent werkt:

- Python 3.12 en Visual Studio Code, met een virtuele omgeving voor je project (zie [Voorbereidingen](../../algemeen/voorbereidingen.md)).
- De Daheng Galaxy-driver en de Avans DahengLibrary, volgens de [Avans Daheng Python documentatie](https://avansmechatronica.github.io/DahengPython/). Je weet vooraf niet of je een **MER-132** of een **MER-133** krijgt. Installeer de driver daarom met ondersteuning voor zowel de netwerk- (GigE) als de USB3-aansluiting.
- `opencv-python` en `numpy`.

:::{note}
**Controle thuis, zonder camera.** Draai `DahengStreamExample.py`. Het programma moet starten zonder importfout en melden: *"Geen camera gevonden of kan camera niet openen."* Dan staan Python, OpenCV, de driver en de library goed.
:::

## Zo werk je in het practicum

Een practicum duurt 90 minuten, waarvan je 75 minuten effectief werkt:

| Onderdeel | Minuten |
|---|---|
| Opstelling bouwen en belichting kiezen | 5 |
| Kernopdrachten | 60 |
| Logboek bijwerken en terugblikken | 10 |

Opdrachten met **(extra)** zijn verdieping. Je kiest zelf welke opdrachten je doet: ben je al thuis in een onderwerp, ga dan door naar een extra opdracht of een eigen experiment.

**Werkwijze, elke keer hetzelfde**

1. **Leervraag**: schrijf in je logboek wat je vandaag wilt leren en welke opdrachten je daarvoor kiest.
2. **Opstelling**: bouw je opstelling en kies de belichting. Maak een foto van je opstelling. Gebruik daarbij wat je in LU1 hebt geleerd over lens, spacers en verlichting.
3. **Live kijken**: beoordeel eerst het ruwe camerabeeld en het histogram. Pas daarna ga je bewerken.
4. **Parameters live draaien** met trackbars (sliders) in een OpenCV-venster.
5. **Vastleggen**: sla beelden op als PNG, met de gebruikte parameters in de bestandsnaam.
6. **Logboek**: vul per opdracht het blok in je logboek in: *beeld, code, parameters, wat zag ik, waarom*. Download de [Word-template van het logboek](logboek.md).
7. **Terugblikken**: heb je antwoord op je leervraag, en wat neem je mee naar het volgende practicum?

**Tweetallen.** Je werkt met z'n tweeën aan één opstelling. Wissel per opdracht van rol: de één bedient de opstelling (voorwerpen, licht, camera), de ander programmeert. Ieder van jullie houdt een eigen logboek bij en moet elke keuze zelf kunnen uitleggen.

**Voorwerpen.** Alle opdrachten doe je met **alledaagse voorwerpen**: pen, telefoon, sleutel, munten, paperclips, schaar, USB-stick, batterij, elastiekjes, post-its, kleurpotloden, bankpas. Neem zelf een paar spullen mee.

## Je schrijft zelf de code

In het practicum schrijf je **zelf** de Python-code voor elke opdracht. Je begint elke keer met de [practicum template](practicum_template.md): een script dat de camera opent, het live beeld toont, sliders heeft voor ExposureTime en Gain, met toets **t** (trigger) de analyse start op het huidige beeld, en met toets **s** beelden opslaat. Kopieer de template aan het begin van het practicum (bijvoorbeeld naar `practicum_2.py`) en schrijf je eigen code in twee functies:

- `maak_sliders()`: de sliders die je voor de opdracht nodig hebt;
- `verwerk(beeld)`: je beeldbewerking. Het resultaat verschijnt in het venster *Resultaat*.

Bij elke opdracht staat een **tip** met de OpenCV-functies die je kunt gebruiken. Hoe je ze precies aanroept, zoek je op in de notebooks van het werkcollege of in de [OpenCV-documentatie](https://docs.opencv.org/4.x/).

**Van Colab naar je eigen laptop.** De code uit de notebooks werkt lokaal bijna hetzelfde. De verschillen: `cv2.imshow` in plaats van `cv2_imshow`, `cv2.waitKey` in een lus, en `camera.grab_frame()` in plaats van `cv2.imread`.

## De practica

```{toctree}
:maxdepth: 1

practicum_template.md
logboek.md
practicum_1_daheng_histogram.md
practicum_2_morfologie.md
practicum_3_filters_segmentatie.md
practicum_4_blobs_meten.md
practicum_5_kleurdomeinen.md
practicum_6_edge_detectie.md
```
