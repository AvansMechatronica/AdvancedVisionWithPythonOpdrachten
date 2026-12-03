# Practicum Licht

**Hoe beïnvloedt licht de kwaliteit en bruikbaarheid van een beeld voor inspectiedoeleinden?**

Licht is een essentieel aspect bij beeldvorming. Goede verlichting is daarom een vereiste bij elk beeldvormingssysteem. In dit practicum ga je aan de slag met een Daheng camera en Galaxy Viewer, de Daheng software om camerainstellingen aan te passen.

**Hoort bij:** [Reader LU1](lu1_reader.md), hoofdstuk 2 *Belichting in machine vision*.

**Logboek:** houd je metingen, observaties en antwoorden bij in het [logboek practicum LU1](lu1_practicum_opdrachten.md#logboek).

**Tijd:** 75 minuten effectief: opstelling en camera-instellingen 10, opdracht 1 15, opdracht 2 15, opdracht 3 10, opdracht 4 10, opdracht 5 met eindopdracht 15.

## Materiaal

Opstelling:

- Daheng camera met 8-12 mm lens
- Rode, groene, blauwe, zwarte voorwerpen
- Wit papier, zwart papier, aluminiumfolie, mat en glanzend plastic
- Verschillende lichtbronnen:
  - LED wit
  - warm wit
  - koud wit

### Verlichting

In dit practicum maken we gebruik van LED-lichtbronnen die ingesteld kunnen worden op: (1) LED wit, (2) warm wit en (3) koud wit.

In het RGB-kleursysteem zijn de kleuren opgebouwd uit Rood, Groen en Blauw. De kleur zwart komt digitaal overeen met de waarden R=0, G=0 en B=0. Voor een 8-bit beeldvormingssysteem heeft wit digitaal de waarden R=255, G=255 en B=255.

Witte lichtkleuren bij LED-verlichting worden echter niet uitgedrukt in RGB-waarden, maar in Kelvin (K), omdat ze een kleurtemperatuur hebben in plaats van een mengsel van de drie RGB-kleuren.

- LED wit (neutraal / helder wit): ca. 4000K (RGB-benadering: R=255, G=255, B=250)
- Warm wit: 2700K – 3000K (RGB-benadering met een gele gloed: R=255, G=241, B=224)
- Koud wit (daglicht): 5000K – 6500K (RGB-benadering met een blauwe gloed: R=225, G=235, B=255)

## Opdracht 1: Het zichtbare spectrum en kleurwaarneming (15 minuten, plus 10 minuten opstelling en instellingen)

**Leerdoel:** je begrijpt dat camera's kleurinformatie registreren via RGB-kanalen en dat objectkleur afhangt van de lichtbron.

### Camera-instellingen

Voor dit practicum worden enkele automatische camerafuncties uitgeschakeld. Hierdoor blijven de instellingen tijdens alle metingen gelijk en zijn de resultaten onderling vergelijkbaar.

**White balance auto**

- *Functie:* white balance (witbalans) corrigeert kleurafwijkingen die worden veroorzaakt door de kleur van de lichtbron. Het doel is ervoor te zorgen dat een wit object ook daadwerkelijk wit wordt weergegeven.
- *Effect van white balance ON:* de camera probeert automatisch de kleur van de lichtbron te bepalen en corrigeert de RGB-kanalen zodat kleuren natuurlijk ogen.
- *Effect van white balance OFF:* de camera voert geen kleurcorrectie uit. Veranderingen in de lichtkleur worden daardoor direct zichtbaar in het beeld.
- *Waarom uitschakelen?* In dit practicum willen we juist onderzoeken hoe verschillende lichtbronnen de waargenomen kleur beïnvloeden.

**Gain auto**

- *Functie:* gain is een elektronische versterking van het camerasignaal.
- *Effect van hoge gain:* beeld wordt helderder; beeldruis neemt toe; kleine kleur- en intensiteitsverschillen worden minder betrouwbaar.
- *Effect van lage gain:* minder ruis; betere beeldkwaliteit; hogere lichtintensiteit of een langere belichtingstijd nodig.
- *Waarom uitschakelen?* Wanneer gain automatisch wordt aangepast, kunnen helderheidsverschillen veroorzaakt door de lichtbron gedeeltelijk door de camera worden gecompenseerd. Daardoor worden de meetresultaten minder betrouwbaar.

**Exposure auto**

- *Functie:* exposure bepaalt hoe lang de beeldsensor licht verzamelt voordat een beeld wordt opgeslagen.
- *Effect korte exposure:* donkerder beeld; minder bewegingsonscherpte; minder kans op overbelichting.
- *Effect lange exposure:* helderder beeld; meer lichtinformatie; grotere kans op overbelichting of bewegingsonscherpte.
- *Waarom uitschakelen?* Wanneer exposure automatisch wordt aangepast, maakt de camera donkere scènes vanzelf helderder. Hierdoor worden verschillen tussen de gebruikte lichtbronnen minder zichtbaar.

**Waarom worden alle automatische functies uitgeschakeld?**

Bij een experiment wil je slechts één variabele tegelijk veranderen. In dit practicum onderzoeken we de invloed van de lichtbron. Als White Balance, Gain of Exposure automatisch worden aangepast, verandert de camera zelf ook instellingen en wordt het moeilijk om de invloed van het licht te beoordelen.

Stel daarom met Galaxy Viewer de camera in op:

- White Balance Auto = OFF
- Gain Auto = OFF
- Exposure Auto = OFF

Zo verandert alleen de lichtbron en blijven de camera-instellingen gelijk.

### Instellen van de lens

Voordat het experiment wordt uitgevoerd, moet de camera correct worden scherpgesteld. Een onscherp beeld maakt het moeilijk om kleuren en helderheden goed te beoordelen.

**Focus.** Met de focusring wordt bepaald op welke afstand objecten scherp worden weergegeven.

1. Plaats een wit vel A4-papier op de werktafel en positioneer de camera zodanig dat het papier grotendeels zichtbaar is.
2. Draai voorzichtig aan de focusring.
3. Zoek de stand waarbij de randen van het papier het scherpst zichtbaar zijn.
4. Verander de focusinstelling daarna niet meer.

**Diafragma (F-stop).** Het diafragma regelt hoeveel licht door de lens op de sensor valt.

- Lager F-getal → meer licht.
- Hoger F-getal → minder licht.

In dit practicum wordt nog niet nader ingegaan op de exacte werking van het diafragma. Stel het diafragma in op het midden van het bereik.

**Waarom deze instellingen vastzetten?** Net zoals white balance, gain en exposure tijdens het experiment niet mogen veranderen, moeten ook de lensinstellingen constant blijven. Alleen dan kunnen verschillen in het beeld worden toegeschreven aan de gebruikte lichtbron.

### Experiment

Doorloop de volgende stappen:

**Stap 1:** Maak onder verschillende witlicht-lichtbronnen opnames van het witte A4-papier en sla deze beelden en het histogram op. Let op de naamgeving, zodat je later de beelden nog een keer kunt inspecteren om de vragen te beantwoorden. Gebruik de volgende witlichtkleuren:

- LED wit,
- warm wit,
- koud wit.

**Stap 2:** White balance inschakelen.

**Stap 4:** Maak onder verschillende witlicht-lichtbronnen opnames van het witte A4-papier en sla deze beelden en het histogram op. Let op de naamgeving, zodat je later de beelden nog een keer kunt inspecteren om de vragen te beantwoorden. Gebruik de volgende witlichtkleuren:

- LED wit,
- warm wit,
- koud wit.

**Stap 5:** Voer een analyse uit op de gemaakte beelden en beantwoord de volgende vragen:

a. Vergelijk de RGB-waarden die zijn gemeten voor de verschillende lichtbronnen. Welke verschillen vallen op?

b. Waarom levert hetzelfde witte papier verschillende RGB-waarden op onder warm wit, neutraal wit en koud wit licht?

c. Wat verandert er in het beeld indien white balance Auto ON is?

d. Waarom wordt een wit object onder verschillende lichtbronnen toch als wit weergegeven wanneer white balance auto is ingeschakeld?

## Opdracht 2: Kleurreflectie en spectrale inhoud van licht (15 minuten)

**Leerdoel:** je begrijpt dat een object alleen die golflengten kan reflecteren die aanwezig zijn in de lichtbron.

**Opstelling:** rood blokje, groen blokje, blauw blokje.

**Camera-instellingen:** White Balance Auto OFF, Gain Auto OFF, Exposure Auto OFF. Lensinstellingen niet meer wijzigen.

### Experiment 1: White Balance OFF

**Stap 1:** Plaats de drie blokjes naast elkaar op een wit A4-papier.

**Stap 2:** Maak een opname onder de volgende lichtcondities:

- warm wit,
- neutraal wit,
- koud wit.

**Stap 3:** Noteer je observaties. Gebruik hiervoor de volgende vragen:

- Welk blokje verandert het meest?
- Welk blokje blijft het best zichtbaar?
- Worden sommige kleuren donkerder?

### Experiment 2: White Balance ON

Bij dit experiment zet je de white balance aan. Voer de volgende stappen uit:

**Stap 1:** Plaats de drie blokjes naast elkaar op een wit A4-papier.

**Stap 2:** Maak een opname onder de volgende lichtcondities:

- warm wit,
- neutraal wit,
- koud wit.

**Stap 3:** Noteer je observaties. Gebruik hiervoor de volgende vragen:

- Welk blokje verandert het meest?
- Welk blokje blijft het best zichtbaar?
- Worden sommige kleuren donkerder?

### Experiment 3: Gebruik zuiver RGB-licht

Maak met je telefoon een zuivere rode, groene en blauwe kleur.

- Een rood scherm ontstaat voor de digitale RGB-waarde: R=255, G=0 en B=0.
- Een groen scherm ontstaat voor de digitale RGB-waarde: R=0, G=255 en B=0.
- Een blauw scherm ontstaat voor de digitale RGB-waarde: R=0, G=0 en B=255.

**Stap 1:** Verlicht de blokjes met:

- rood scherm, en noteer de observatie,
- groen scherm, en noteer de observatie,
- blauw scherm, en noteer de observatie.

## Opdracht 3: Reflectie en absorptie (10 minuten)

In deze opdracht ga je aan het werk met materiaaleigenschappen die invloed hebben op reflectie en absorptie van licht.

**Leerdoel:** je begrijpt:

- waarom iets zwart lijkt;
- waarom iets wit lijkt;
- het verschil tussen diffuse en spiegelende reflectie;
- het effect van transmissie.

**Materiaal:** wit papier, zwart papier, aluminiumfolie, mat kunststof, glanzend kunststof, prisma.

### Experiment

Bij de experimenten wordt onderscheid gemaakt tussen wit papier, zwart papier, aluminiumfolie, en mat / glanzend kunststof.

Belicht wit papier, zwart papier en aluminiumfolie onder dezelfde hoek met wit licht.

- Meet de pixel-RGB-waarde voor wit papier, zwart papier en aluminiumfolie.

Voor mat kunststof:

- Kantel het materiaal langzaam over enkele graden en maak een opname.
- Observeer:
  - verandert de helderheid?
  - ontstaan er felle lichtvlekken?
  - blijft de kleur gelijk?
  - blijft hetzelfde detail zichtbaar?

Voor glanzend kunststof:

- Kantel het materiaal langzaam over enkele graden en maak een opname.
- Observeer:
  - verandert de helderheid?
  - ontstaan er felle lichtvlekken?
  - blijft de kleur gelijk?
  - blijft hetzelfde detail zichtbaar?

## Opdracht 4: Contrast creëren (10 minuten)

**Leerdoel:** je leert dat contrast niet vanzelf ontstaat, maar kan worden ontworpen.

### Experiment A

Leg voorwerpen op verschillende achtergronden. Bijvoorbeeld:

- rode dop op rode achtergrond,
- rode dop op blauwe achtergrond.

**Opdracht:** vergelijk de histogrammen en noteer je observatie. Gebruik hiervoor het kleurcontrast en het helderheidscontrast.

### Experiment B

Gebruik de kleurencirkel.

<img src="../images/lu1_practicum/kleurencirkel.png" width="250px" alt="Kleurencirkel met complementaire kleuren"/>

*Figuur: kleurencirkel met complementaire kleuren*

**Voorwerpen:** rood, groen, blauw, geel.

**Achtergronden:** complementaire kleuren. Dit zijn kleuren die tegenover elkaar staan in de kleurencirkel.

**Bepalen:** welke complementaire kleur zou je kiezen als achtergrond om de detectie van een rood object zo betrouwbaar mogelijk te maken? Motiveer je keuze met behulp van de kleurencirkel.

## Opdracht 5: Verlichtingstechnieken (15 minuten, inclusief eindopdracht)

**Leerdoel:** je ontdekt dat de keuze van verlichting een grote invloed heeft op welke informatie zichtbaar wordt in een beeld. De optimale verlichting hangt af van de inspectietaak.

**Benodigdheden:**

- Camera
- LED-lamp
- Vel wit papier
- Metalen munt
- Opgeschuurd stukje metaal of schuurpapier
- Kunststof dop met gat
- Schroef of moer
- Liniaal

### Experiment 1: Frontlight

**Opstelling:** plaats de lichtbron zo dicht mogelijk bij de camera-as.

**Te inspecteren object:** munt of kunststof dop.

**Opdracht:**

1. Maak een opname.
2. Beschrijf de zichtbaarheid van:
   - vorm
   - textuur
   - krassen
   - contouren

**Reflectievraag:** wanneer zou je frontlight kiezen?

### Experiment 2: Zijlicht (dark field principe)

**Opstelling:** plaats de lamp onder een hoek van ongeveer 10° tot 30° ten opzichte van het oppervlak.

**Te inspecteren object:** schuurpapier, munt of een metalen oppervlak met krasjes.

**Opdracht:**

1. Maak een opname met frontlight.
2. Maak een opname met zijlicht.
3. Vergelijk beide beelden.

**Reflectievraag:** welke verlichting is beter voor krasdetectie?

### Experiment 3: Backlight

**Opstelling:** plaats de lichtbron achter het object.

Camera → Object → Lichtbron

**Te inspecteren object:** ring, kunststof dop met gat, moer, liniaal.

**Opdracht:**

1. Maak een silhouetopname.

**Reflectievraag:** voor welke inspectie is backlight ideaal?

### Experiment 4: Diffuus licht

**Opstelling:** plaats een wit vel papier tussen lamp en object.

Lamp → Papier → Object → Camera

**Te inspecteren object:** glanzende munt of metalen onderdeel.

**Opdracht:**

1. Maak een foto zonder diffuser.
2. Maak een foto met diffuser.
3. Vergelijk de reflecties.

**Reflectievraag:** waarom wordt diffuus licht vaak gebruikt bij glanzende producten?

### Experiment 5: Direct licht

**Opstelling:** richt een felle LED rechtstreeks op een metalen oppervlak.

**Te inspecteren object:** munt of glanzend metaal.

**Opdracht:**

1. Maak een opname.
2. Zoek gebieden waarin details verdwijnen.

**Reflectievraag:** waarom vermijden industriële vision-systemen vaak direct licht op glanzende oppervlakken?

## Eindopdracht: Kies de juiste verlichting

Vul onderstaande tabel in (in je logboek):

| Inspectietaak | Beste verlichting |
|---|---|
| Krasdetectie | |
| Diameter meten | |
| Kleurcontrole | |
| Glanzend object inspecteren | |
| Gatdetectie | |
| Oppervlaktetextuur beoordelen | |
