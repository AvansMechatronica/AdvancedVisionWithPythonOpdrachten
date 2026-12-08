# Python 1: Licht en breking

Bij deze opdrachten hoort de presentatie **Python 1 - Introductie Python**. Je rekent met Python aan licht en breking uit hoofdstuk 2 van de reader (*Belichting in Machine Vision*). Je begint in de les en maakt de opdrachten in je eigen tijd af. Ze worden niet afgetekend: bij elke opdracht staat een **controlewaarde**, zodat je zelf kunt zien of je uitkomst klopt.

Je leert in deze opdrachten:
- een Python-programma maken en starten in Visual Studio Code
- tekst en getallen afdrukken met `print()` en f-strings
- rekenen met variabelen
- invoer vragen met `input()` en omzetten naar een getal met `float()`
- functies uit de bibliotheek `math` gebruiken

:::{note}
Heb je Python en Visual Studio Code nog niet geïnstalleerd? Volg dan eerst [Installatie Python en Visual Code](../../algemeen/installatie_visual_code_python.md) en [Voorbereidingen](../../algemeen/voorbereidingen.md).
:::

## Opdracht 1: Je eerste programma in VS Code

1. Maak een map `python_1` in je projectmap en open die in VS Code (*File > Open Folder*).
2. Kies rechtsonder de Python-omgeving `.venv` (Python 3.12).
3. Maak een nieuw bestand `opdracht_1.py` en typ:

```python
print("Hallo, ik ben klaar voor Advanced Vision!")
print("Python rekent ook:", 3 * 4 + 2)
```

4. Start het programma met de **Run**-knop rechtsboven of met `Ctrl + F5`.

**Controle:** in de terminal onderin staat `Python rekent ook: 14`.

:::{tip}
Maak expres een fout: haal een aanhalingsteken weg en start opnieuw. Lees de foutmelding. Op welke regel zit de fout volgens Python?
:::

## Opdracht 2: Hoe snel gaat licht in glas?

In de reader staat de brekingsindex:

$$
n = \frac{c}{v}
$$

met $c$ de lichtsnelheid in vacuüm (299 792 km/s) en $v$ de lichtsnelheid in het materiaal. Draai je de formule om, dan krijg je $v = c / n$.

1. Maak `opdracht_2.py`. Zet de lichtsnelheid in een variabele `c`.
2. Maak variabelen voor de brekingsindex van water (1,33), acryl (1,49) en glas (1,50). Let op: Python gebruikt een **punt** als decimaalteken.
3. Bereken voor elk materiaal de lichtsnelheid en druk die af met een f-string, afgerond op hele km/s:

```python
print(f"Licht in glas: {v_glas:.0f} km/s")
```

4. Bereken ook hoeveel procent langzamer licht in glas gaat dan in vacuüm.

**Controle:** water 225 408 km/s, acryl 201 203 km/s, glas 199 861 km/s. In glas gaat licht 33,3% langzamer.

## Opdracht 3: De gebruiker kiest het materiaal

Een programma wordt pas handig als de gebruiker zelf getallen kan invoeren.

1. Maak `opdracht_3.py`. Vraag met `input()` de naam van het materiaal.
2. Vraag de brekingsindex. `input()` geeft altijd **tekst** terug; maak er met `float()` een getal van.
3. Druk de lichtsnelheid af, met de naam van het materiaal in de zin.

```python
n = float(input("Brekingsindex: "))
```

**Controle:** invoer `glas` en `1.5` geeft `In glas gaat licht 199861 km/s`.

:::{tip}
Wat gebeurt er als je `1,5` typt in plaats van `1.5`? Lees de foutmelding: welk woord in de melding vertelt wat er mis is?
:::

## Opdracht 4: De wet van Snellius

Valt licht schuin op een grensvlak, dan buigt het af. De reader geeft de wet van Snellius:

$$
n_1 \sin(\theta_1) = n_2 \sin(\theta_2)
$$

Omgeschreven naar de brekingshoek:

$$
\theta_2 = \arcsin\left(\frac{n_1 \sin(\theta_1)}{n_2}\right)
$$

1. Maak `opdracht_4.py` en zet bovenaan `import math`.
2. Vraag $n_1$, $n_2$ en de invalshoek in graden.
3. `math.sin()` en `math.asin()` rekenen in **radialen**. Zet de hoek om met `math.radians()` en het antwoord terug met `math.degrees()`.
4. Druk de brekingshoek af, afgerond op één decimaal.

**Controle:** van lucht ($n_1$ = 1,0) naar glas ($n_2$ = 1,5) met een invalshoek van 30° geeft een brekingshoek van 19,5°.

:::{tip}
Probeer ook eens de andere kant op: van glas (1,5) naar lucht (1,0) met een invalshoek van 50°. Je krijgt een foutmelding. Kun je met de formule verklaren waarom? Hoe je een programma zelf zulke gevallen laat afvangen, leer je in Python 2.
:::

## Opdracht 5 (uitdaging): Dispersie

De brekingsindex hangt af van de golflengte. In glas is $n$ voor blauw licht ongeveer 1,53 en voor rood licht ongeveer 1,51. Daardoor wordt wit licht in een prisma uitgesplitst in kleuren, en hebben lenzen een iets ander brandpunt voor elke kleur (chromatische aberratie, reader H3).

1. Bereken voor een invalshoek van 30° (vanuit lucht) de brekingshoek voor blauw en voor rood licht.
2. Druk beide hoeken en het verschil af, afgerond op twee decimalen.
3. Verander de invalshoek naar 60°. Wordt het verschil groter of kleiner?

**Controle:** bij 30° is blauw 19,07° en rood 19,34°; het verschil is 0,26°.

## Uitwerkingen

De uitwerkingen staan in de repository in `Workspace/LU1/oplossingen/python_1`. Kijk er pas in als je zelf een werkende versie hebt, of als je echt vastzit.
