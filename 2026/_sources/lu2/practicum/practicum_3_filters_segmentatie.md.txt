# Practicum 3: Filters en segmentatie

**Hoort bij:** werkcollege 4 (Filters en convolutie) en het segmentatiedeel van werkcollege 5 (Blobs en segmentatie). Notebooks *Filters* en *Segmentation Watershed*.

Kopieer de [practicum template](practicum_template.md) naar `practicum_3.py` en schrijf je code in `maak_sliders()` en `verwerk()`.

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

Schrijf code met twee sliders: één om het filter te kiezen (mean, Gaussian of mediaan) en één voor de kernelgrootte. Maak een ruizig beeld met hoge Gain en probeer kernel 3, 7 en 15. Zoom in op de rand van de pen. Welk filter haalt de ruis weg en houdt de rand scherp?

:::{tip}
`cv2.blur()`, `cv2.GaussianBlur()` en `cv2.medianBlur()`. Gaussian en mediaan willen een oneven kernelgrootte: maak van de sliderwaarde `2 * k + 1`. Inzoomen kan met NumPy-slicing (`beeld[y1:y2, x1:x2]`) en `cv2.resize()`.
:::

### Opdracht 2: Filter vóór de drempel (15 min)

Breid je code uit: filter, maak daarna een binair beeld en tel de losse vlekjes. Zet het aantal in beeld. Wat doet het filter met dat aantal?

:::{tip}
`cv2.threshold()` (eventueel met Otsu), `cv2.connectedComponents()` (geeft het aantal labels terug, inclusief de achtergrond) en `cv2.putText()`.
:::

### Opdracht 3: Aanliggende munten (25 min)

Na de drempel zijn de munten één grote vlek. Schrijf code die ze scheidt met watershed, zoals in het notebook. Kleur elke munt in een eigen kleur. Wat gebeurt er met glimlichten op de munten?

:::{tip}
De stappen uit het notebook *Segmentation Watershed*: `cv2.morphologyEx()` (opening), `cv2.dilate()` (zeker achtergrond), `cv2.distanceTransform()` en `cv2.threshold()` (zeker voorgrond), `cv2.subtract()` (onbekend gebied), `cv2.connectedComponents()` (markers) en tot slot `cv2.watershed()`.
:::

### Opdracht 4: K-means (extra, 15 min)

Schrijf code die de scène segmenteert met K-means, met een slider voor K (2, 3 of 4). Wanneer vindt K-means de voorwerpen, en wanneer de schaduwen?

:::{tip}
`beeld.reshape((-1, 3))` en `np.float32()`, dan `cv2.kmeans()` met `cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER`. Terug naar een beeld met `centers[labels.flatten()]` en `.reshape(beeld.shape)`. K-means is traag: verklein het beeld eerst met `cv2.resize()`.
:::

### Opdracht 5: Kies je keten (5 min)

Schrijf in je logboek welk filter, welke kernel en welke segmentatie je voor deze scène kiest, en waarom.

## Check voor jezelf

Je hebt dit practicum afgerond als je dit hebt: gescheiden munten in een overlay, met je gekozen keten in het logboek.

Vergeet niet terug te blikken in je [logboek](logboek.md): heb je antwoord op je leervraag?
