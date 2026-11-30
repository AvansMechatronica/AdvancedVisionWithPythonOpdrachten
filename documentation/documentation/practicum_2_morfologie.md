# Practicum 2: Morfologie

**Hoort bij:** werkcollege 3 (NumPy en morfologie). Notebooks *NumPy en maskers* en *Morphologie*.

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

Fotografeer dezelfde voorwerpen met frontlight en met backlight, en maak van beide een binair beeld met een drempel. Welke geeft het schoonste resultaat? Waarom? Denk aan schaduw en reflectie op metaal.

### Opdracht 2: Ruis weg (15 min)

Haal de snippers weg met *opening*. Probeer kernelgrootte 3, 5, 9 en 15. Wanneer verdwijnt de ruis? En wanneer verdwijnen ook de dunne delen van de paperclip?

### Opdracht 3: Gaten (15 min)

Wat gebeurt er met het gat in de sleutelkop en de ruimte tussen de schaarbladen bij *closing*? Vergelijk een rechthoekige en een elliptische kernel (`cv2.getStructuringElement`).

### Opdracht 4: Rand (15 min)

Bepaal de rand van elk voorwerp: binair beeld min geërodeerd beeld. Teken die rand in kleur over het live camerabeeld.

### Opdracht 5: Live en tellen (extra, 15 min)

Maak sliders voor de kernelgrootte en het aantal iteraties. Tel met `np.count_nonzero` hoeveel pixels wit zijn. Kijk hoe dat getal verandert als je een paperclip toevoegt of weghaalt.

## Aftekenen

Een binair beeld vóór en na het opschonen, met de gekozen operatie en kernel, en een logboekregel waarom je die koos.
