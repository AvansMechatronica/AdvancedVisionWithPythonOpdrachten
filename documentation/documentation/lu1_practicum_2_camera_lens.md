# Practicum Camera en lens

**Onderwerp:** belichting en lensinstellingen  
**Duur:** 90 minuten, waarvan 75 minuten effectief: voorbereiding 5, opdracht 1 tot en met 4 elk 15, eindopdracht 10. Opdracht 5 is extra.  
**Software:** Daheng Galaxy Viewer  
**Hardware:** Daheng-camera, lens met instelbaar diafragma, statief, testobject, constante verlichting

**Hoort bij:** [Reader LU1](lu1_reader.md), hoofdstuk 3 *Waarom een lens gebruiken* en hoofdstuk 4 *Hoe werkt een digitale camera*.

**Logboek:** houd je metingen, observaties en antwoorden bij in het [logboek practicum LU1](lu1_practicum_opdrachten.md#logboek). Alle meettabellen hieronder staan ook in het logboek.

## Leerdoelen

Na afloop kun je:

1. de invloed van sluitertijd op helderheid en bewegingsonscherpte verklaren;
2. de invloed van f-stop op lichtopbrengst beschrijven;
3. de omgekeerde kwadratenwet experimenteel verifiëren;
4. het verschil uitleggen tussen belichting via sluitertijd en via gain;
5. de werking van white balance onderzoeken;
6. de samenhang tussen lensinstellingen en beeldkwaliteit beoordelen.

## Voorbereiding (5 minuten)

**Opstelling**

- Daheng camera op statief
- Object op vaste afstand (bijvoorbeeld een geprinte Siemens-ster of tekstblad)
- Continue LED-verlichting
- Galaxy Viewer opgestart

**Startinstellingen**

| Instelling | Exposure | Gain | White balance | Gamma | Lens focus |
|---|---|---|---|---|---|
| Waarde | Auto off | 0 dB | Auto off | Standaard | Vast ingesteld |

Noteer alle instellingen in een meettabel in je logboek.

## Opdracht 1: Sluitertijd versus helderheid (15 minuten)

**Leerdoel:** ontdekken dat de sensor meer licht verzamelt wanneer de sluitertijd wordt verhoogd.

**Instellingen**

- Diafragma constant, bijv. f/5,6
- Gain = 0 dB

**Meetreeks**

| Sluitertijd | 500 µs | 1 ms | 2 ms | 4 ms | 8 ms | 16 ms |
|---|---|---|---|---|---|---|
| Rode pixelwaarde | | | | | | |
| Groene pixelwaarde | | | | | | |
| Blauwe pixelwaarde | | | | | | |

**Opdracht.** Maak voor iedere sluitertijd een opname en sla deze op. Zorg voor een bestandsnaam met daarin de sluitertijd, zodat je de opname later kunt gebruiken. Open de gemaakte beelden met het programma Paint, selecteer in het beeld een vaste pixellocatie, bepaal voor deze pixel de RGB-waarde en noteer deze in de tabel.

**Vragen**

1. Wat gebeurt er met de helderheid? Vergelijk hiervoor twee gemaakte opnames.
2. Verdubbelt de helderheid ongeveer wanneer de sluitertijd wordt verdubbeld?
3. Welke instelling geeft overbelichting?
4. Om bewegingsonscherpte te voorkomen wordt de sluitertijd op bijvoorbeeld 10 microseconden (µs) gezet.
   1. Wat is het effect op de beeldintensiteit?
   2. Hoe kan met verlichting de beeldintensiteit worden verbeterd?

## Opdracht 2: f-stop en de omgekeerde kwadratenwet (15 minuten)

**Leerdoel:** ontdekken dat de lichtdoorlaat van een lens niet lineair verandert.

**Theorie.** Voor een lens geldt:

$$
L \propto \frac{1}{N^{2}}
$$

waarbij:

- $L$ = hoeveelheid licht
- $N$ = f-stop

**Meetreeks en meetwaarde**

| f-stop | 2,8 | 4 | 5,6 | 8 | 11 |
|---|---|---|---|---|---|
| Rode pixelwaarde | | | | | |
| Groene pixelwaarde | | | | | |
| Blauwe pixelwaarde | | | | | |

**Opdracht.** Voor deze opdracht blijft de sluitertijd constant. Maak voor iedere f-stop-waarde een opname en sla deze op. Zorg voor een bestandsnaam met daarin de f-stop-waarde, zodat je de opname later kunt gebruiken. Open de gemaakte beelden met Paint, selecteer in het beeld een vaste pixellocatie, bepaal voor deze pixel de RGB-waarde en noteer deze in de tabel.

**Vragen**

1. Hoeveel licht verlies je bij één f-stop-stap?
2. Is de relatie lineair?
3. Waarom moet de sluitertijd worden aangepast wanneer het f-getal stijgt?

## Opdracht 3: Verifiëren van de omgekeerde kwadratenwet (15 minuten)

**Leerdoel:** leren dat lichtsterkte afneemt met het kwadraat van de afstand.

**Opstelling.** Plaats de lamp op verschillende afstanden van het object. De camera-instellingen blijven gelijk.

**Meetreeks en meetwaarde**

| Verlichtingsafstand | 20 cm | 40 cm | 60 cm | 80 cm |
|---|---|---|---|---|
| Rode pixelwaarde | | | | |
| Groene pixelwaarde | | | | |
| Blauwe pixelwaarde | | | | |
| Helderheidswaarde (R+G+B)/3 | | | | |

**Opdracht.** Voor deze opdracht blijven de sluitertijd en de f-stop constant. Maak voor iedere verlichtingsafstand een opname en sla deze op. Zorg voor een bestandsnaam met daarin de afstand, zodat je de opname later kunt gebruiken. Open de gemaakte beelden met Paint, selecteer in het beeld een vaste pixellocatie, bepaal voor deze pixel de RGB-waarde en noteer deze in de tabel. Bereken ook de helderheidswaarde op de pixellocatie door de rood-, groen- en blauwwaarde op te tellen en door 3 te delen, en noteer deze waarde in de tabel.

**Theorie.** Bij de omgekeerde kwadratenwet geldt:

$$
E \propto \frac{1}{r^{2}}
$$

of expliciet voor verlichting:

$$
E = \frac{I}{r^{2}}
$$

waarbij:

- $E$ = verlichtingssterkte (illuminance), uitgedrukt in lux (lx);
- $r$ = afstand tussen de lichtbron en het verlichte oppervlak, uitgedrukt in meter (m);
- $I$ = lichtsterkte van de lichtbron, uitgedrukt in candela (cd).

**Vragen.** Gebruik voor de lichtsterkte $I$ de berekende helderheidswaarde van de eerste opname.

1. Wat gebeurt er met de helderheid als de afstand verdubbelt?
2. Komt dit overeen met de theorie?
3. Welke invloed heeft dit op camera-opstellingen in de industrie?

## Opdracht 4: Sluitertijd versus gain (15 minuten)

**Leerdoel:** ontdekken dat beide instellingen een helderder beeld geven, maar niet dezelfde beeldkwaliteit leveren.

**Opdracht.** Stel de camera in op Gain = 0 dB en sluitertijd = 10 ms. Stel de f-stop en focus zo in dat er een goed beeld ontstaat, maak een opname en sla deze op met de bestandsnaam `Gain_0_sluitertijd_10ms`. Zet nu de sluitertijd op 2 ms. Maak voor iedere gain-waarde een opname en sla deze op. Zorg voor een bestandsnaam met daarin de gain- en sluiterwaarde, zodat je de opname later kunt gebruiken. Open de gemaakte beelden met Paint, selecteer in het beeld een vaste pixellocatie, bepaal voor deze pixel de RGB-waarde en noteer deze in de tabel. Bereken ook de helderheidswaarde (R+G+B)/3 en noteer deze in de tabel.

**Meetreeks en meetwaarde**

| Gain-waarde | 0 dB | 6 dB | 12 dB | 18 dB |
|---|---|---|---|---|
| Rode pixelwaarde | | | | |
| Groene pixelwaarde | | | | |
| Blauwe pixelwaarde | | | | |
| Helderheidswaarde (R+G+B)/3 | | | | |

**Vragen**

1. Welke beelden hebben meer ruis?
2. Welke instelling geeft de beste beeldkwaliteit?
3. Waarom wordt gain in machine vision vaak zo laag mogelijk gehouden?

## Opdracht 5: White balance (extra, 10 minuten)

White balance heb je ook in het practicum Licht onderzocht. Doe deze opdracht als je tijd over hebt.

**Leerdoel:** ontdekken dat kleur niet alleen van het object afhangt, maar ook van de lichtbron.

**Werkwijze.** Fotografeer een wit vel papier onder:

- daglicht
- LED-verlichting
- smartphone-zaklamp

- *Situatie A:* white balance uit.
- *Situatie B:* auto white balance aan.

**Vragen**

1. Welke kleurzweem ontstaat?
2. Welke instelling geeft het meest neutrale wit?
3. Waarom is kleurkalibratie belangrijk voor inspectietoepassingen?

## Eindopdracht (10 minuten)

Beantwoord de volgende vragen.

**Situatie 1.** Stel dat je een snel bewegend product op een transportband moet inspecteren. Welke instellingen kies je voor:

- sluitertijd,
- f-stop,
- gain,
- verlichting?

**Situatie 2.** Stel dat je een stilstaand product op een transportband moet inspecteren. Welke instellingen kies je voor:

- sluitertijd,
- f-stop,
- gain,
- verlichting?
