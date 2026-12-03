# Practicum template

Elk practicum begin je met deze template. Hij regelt de camera, zodat jij je kunt richten op de beeldbewerking.

{download}`Download practicum_template.py <../../../Workspace/LU2/practicum_template.py>`

## Zo gebruik je de template

1. Kopieer `practicum_template.py` (ook te vinden in de map `Workspace/LU2` van deze repository) naar je projectmap en geef hem een nieuwe naam, bijvoorbeeld `practicum_3.py`.
2. Schrijf in `maak_sliders()` de sliders die je nodig hebt. Lees ze in `verwerk()` uit met `slider("naam")`.
3. Schrijf in `verwerk(beeld)` je beeldbewerking. Geef het resultaat terug met `return`. Dat mag een kleurbeeld, een grijsbeeld of een binair beeld zijn.
4. Start het script. Stel met de sliders in het venster *Camera* de belichting in. Met **s** sla je camerabeeld en resultaat op als PNG, met **q** stop je.

:::{tip}
Wil je meer dan één resultaat tonen, bijvoorbeeld ook een histogram? Gebruik dan in `verwerk()` zelf `cv2.imshow("Histogram", ...)` met een eigen vensternaam.
:::

## De template

```{literalinclude} ../../../Workspace/LU2/practicum_template.py
:language: python
```
