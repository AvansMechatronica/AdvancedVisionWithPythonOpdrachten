# Practicum template

Elk practicum begin je met deze template. Hij regelt de camera, zodat jij je kunt richten op de beeldbewerking.

{download}`Download practicum_template.py <../../../Workspace/LU2/practicum_template.py>`

## Zo gebruik je de template

1. Kopieer `practicum_template.py` (ook te vinden in de map `Workspace/LU2` van deze repository) naar je projectmap en geef hem een nieuwe naam, bijvoorbeeld `practicum_3.py`.
2. Schrijf in `maak_sliders()` de sliders die je nodig hebt. Lees ze in `verwerk()` uit met `slider("naam")`.
3. Schrijf in `verwerk(beeld)` je beeldbewerking. Geef het resultaat terug met `return`. Dat mag een kleurbeeld, een grijsbeeld of een binair beeld zijn.
4. Start het script. Stel met de sliders in het venster *Camera* de belichting in. Druk op **t** (trigger) om het huidige camerabeeld te analyseren. Met **s** sla je het geanalyseerde beeld en het resultaat op als PNG, met **q** stop je.

## Trigger: analyse op commando

In de praktijk analyseert een machine vision-systeem niet elk beeld. Een *trigger* geeft het startsein: bijvoorbeeld een sensor die ziet dat er een product onder de camera ligt, of een signaal van de PLC. Pas dan wordt het beeld geanalyseerd.

In de template is de toets **t** jouw trigger:

- Het venster *Camera* toont altijd het live beeld. Zo kun je je voorwerp en de belichting goed neerleggen en instellen.
- Druk je op **t**, dan bewaart de template dat ene beeld en voert `verwerk()` erop uit. Het resultaat zie je in het venster *Resultaat*.
- Het getriggerde beeld blijft staan. Verschuif je een slider, dan zie je meteen het effect op hetzelfde beeld. Zo vergelijk je instellingen eerlijk.
- Nieuw voorwerp neergelegd? Druk weer op **t**.
- Met **l** schakel je naar *live*: dan analyseert de template elk beeld. Handig als je iets wilt zien bewegen. Nog een keer **l** (of **t**) brengt je terug naar de trigger-modus.

:::{note}
Toetsen werken alleen als een van de OpenCV-vensters actief is. Klik dus eerst op het venster *Camera* of *Resultaat*.
:::

:::{tip}
Wil je meer dan één resultaat tonen, bijvoorbeeld ook een histogram? Gebruik dan in `verwerk()` zelf `cv2.imshow("Histogram", ...)` met een eigen vensternaam.
:::

## De template

```{literalinclude} ../../../Workspace/LU2/practicum_template.py
:language: python
```
