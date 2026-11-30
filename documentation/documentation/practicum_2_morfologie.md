# Practicum 2: Morfologie

**Hoort bij:** werkcollege 3 (NumPy en morfologie). Notebooks *NumPy en maskers* en *Morphologie*.

Kopieer de [practicum template](practicum_template.md) naar `practicum_2.py` en schrijf je code in `maak_sliders()` en `verwerk()`.

## Leerdoelen

Na dit practicum kun je:

- de belichting kiezen die een schoon binair beeld oplevert;
- een binair beeld opruimen met de juiste morfologische operatie en kernelgrootte;
- de rand van een voorwerp bepalen.

## Opstelling en belichting

- Voorwerpen op de backlight: een sleutel (met gat in de kop), paperclips, een schaar, elastiekjes.
- Strooi een paar papiersnippers of kruimels als "ruis".
- Backlight geeft een silhouet met veel contrast. In opdracht 1 vergelijk je dat eerst met frontlight op een lichte ondergrond.

## Opdrachten

### Opdracht 1: Front of back? (15 min)

Schrijf code die het camerabeeld omzet naar een binair beeld, met een slider voor de drempel. Bekijk dezelfde voorwerpen met frontlight en met backlight. Welke geeft het schoonste resultaat? Waarom? Denk aan schaduw en reflectie op metaal.

:::{tip}
`cv2.cvtColor()` met `cv2.COLOR_BGR2GRAY`, `cv2.createTrackbar()`, `cv2.threshold()`. Bij backlight zijn de voorwerpen donker: gebruik `cv2.THRESH_BINARY_INV` om ze wit te maken.
:::

### Opdracht 2: Ruis weg (15 min)

Breid je code uit met een *opening* en een slider voor de kernelgrootte. Probeer 3, 5, 9 en 15. Wanneer verdwijnt de ruis? En wanneer verdwijnen ook de dunne delen van de paperclip?

:::{tip}
`cv2.getStructuringElement()` om de kernel te maken en `cv2.morphologyEx()` met `cv2.MORPH_OPEN`. Een slider kan 0 zijn: zorg dat de kernelgrootte minstens 1 is.
:::

### Opdracht 3: Gaten (15 min)

Voeg een *closing* toe. Wat gebeurt er met het gat in de sleutelkop en de ruimte tussen de schaarbladen? Maak een slider waarmee je kiest tussen een rechthoekige en een elliptische kernel en vergelijk.

:::{tip}
`cv2.morphologyEx()` met `cv2.MORPH_CLOSE`. Kernelvormen: `cv2.MORPH_RECT` en `cv2.MORPH_ELLIPSE` in `cv2.getStructuringElement()`.
:::

### Opdracht 4: Rand (15 min)

Schrijf code die de rand van elk voorwerp bepaalt (binair beeld min geërodeerd beeld) en die rand in kleur over het live camerabeeld tekent.

:::{tip}
`cv2.erode()` en `cv2.subtract()`. Kleur de randpixels met een NumPy-masker: `overlay[rand > 0] = (0, 0, 255)`.
:::

### Opdracht 5: Live en tellen (extra, 15 min)

Voeg een slider toe voor het aantal iteraties. Tel hoeveel pixels wit zijn en zet dat getal in beeld. Kijk hoe het verandert als je een paperclip toevoegt of weghaalt.

:::{tip}
De parameter `iterations` van `cv2.morphologyEx()`, `np.count_nonzero()` en `cv2.putText()`.
:::

## Check voor jezelf

Je hebt dit practicum afgerond als je dit hebt: een binair beeld vóór en na het opschonen, met de gekozen operatie en kernel, en een logboekregel waarom je die koos.

Vergeet niet terug te blikken in je [logboek](logboek.md): heb je antwoord op je leervraag?
