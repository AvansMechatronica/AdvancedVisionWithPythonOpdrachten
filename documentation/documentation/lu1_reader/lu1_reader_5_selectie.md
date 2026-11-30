# 5. Selectie van camera en lens

Het kiezen van een geschikte combinatie van camera en lens gebeurt systematisch. Het uitgangspunt is altijd: **welk detail moet je kunnen zien en hoe groot is het object dat je in beeld wilt brengen**.

## Systematische aanpak

Dit hoofdstuk leidt jou door de processtappen die doorlopen kunnen worden om tot een geschikte keuze van camera en lens te komen.

### Bepaal het kleinste detail (resolutie-eis)

Om een detail betrouwbaar te kunnen detecteren in een voorwerp, moet het uiteraard ook in het beeld zichtbaar zijn. Dit betekent dat er meerder pixels nodig zijn om zo een detail te kunnen detecteren. Strikt genomen zou het met 2 pixels net of net niet gaan, en daarom nemen we als vuistregel dat we 3 pixels per dimensie van het detail nodig hebben

Bijvoorbeeld:

- Kleinste detail = 0,1 mm  
  → Benodigde pixelresolutie = 0,1 mm/ 3 ≈ 0,033 mm per pixel

- Maar dus ook : streepje van 1mm lengte en een dikte van 0.1mm

> → Benodigde pixelresolutie = 0,1 mm/ 3 ≈ 0,033 mm per pixel

### Bepaal het benodigde aantal pixels

Gebruik de verhouding tussen totale objectgrootte en het kleinste detail dat je waar wilt nemen om tot het aantal pixels te komen dat we in 1 dimensie nodig hebben. Aangezien we minimaal 3 pixels voor het kleinste detail willen hebben, kunnen we dan het aantal pixels in 1 dimensie vaststellen

$$
\text{Aantal~pixels} = \frac{\text{objectgrootte}}{\text{kleinste~detail}} \times 3
$$

Dit moet dan berekend worden voor zowel breedte als hoogte

Stel dat we object hebben dat de volgende eigenschappen heeft:

- Objectbreedte = 100 mm

- Objecthoogte = 50 mm

- Kleinste detail = 0,1 mm (in breedte en hoogte)

Dan hebben we horizontaal minimaal nodig:

$$
\frac{100}{0,1} \times 3 = 3000\text{~pixels}
$$

En verticaal:  

$$
\frac{50}{0,1} \times 3 = 1500\text{~pixels}
$$

Dus: minimaal **3000 pixels horizontaal en 1500 pixels verticaal** zijn nodig om het voorwerp in zijn geheel, voldoende nauwkeurig in beeld te brengen.

### Kies een camera (sensor)

Selecteer een camera die een sensor heeft die voldoende resolutie heeft (bijv. ≥ 3000 px breed en meer dan 1500 pixels hoog, in geval van het vorige voorbeeld.

Hier kun je, of moet je ook weer een keuze maken. Als je het beeld wilt gebruiken om nauwkeurig te meten, zul je alleen het centrum van de sensor willen gebruiken. Vervormingen en onscherpte door de nog te kiezen lens zijn groter naarmate de beelden verder uit het centrum liggen. Omdat we rekening moeten houden dat de lens (die we nog gaan kiezen) vervormingen en onscherpte zal veroorzaken aan de randen, of beter gezegd buiten het centrum van het beeld, zal alleen het middelste deel van de sensor gebruikt worden. We gebruiken hiervoor de vuistregel halve lengte en halve breedte. Onze sensor moet dan zowel in de lengte als in de breedte 2 maal het aantal pixels hebben die nodig zijn om het object in detail in beeld te brengen.

Als vervorming niet zo interessant is voor jouw toepassing, dan kun je gewoon de eerder berekende objectresolutie ook voor jouw camera aanhouden

Je zou hier nog de pixelgrootte van de sensor mee kunnen nemen in de keuze van de camera. Immers grotere pixels geven minder last van ruis en hebben een grotere gevoeligheid bij minder licht. Eventueel zou je ook kunnen kiezen voor een sensor met meer pixels, de resolutie wordt dan groter. Het nadeel is dat er wel meer data overgedragen moet worden.

Met de keuze van de camera/sensor ligt nu ook de fysieke grootte van de sensor vast.

### Bepaal de benodigde vergroting

De benodigde vergroting $M\ $wordt bepaald door:

$$
M = \frac{\text{sensorhoogte}\text{(}\text{ of breedte}\text{)}}{\text{objecthoogte}\text{(}\text{of breedte}\text{)}}
$$

Als je het object op de hele sensor afbeeldt of een bepaald oppervlak op de sensor wilt afbeelden (Dit laatste noemt men de Field of View, afgekort FOV)

Als je vanwege nauwkeurigheid de helft (of eigenlijk een kwart, namelijk de helft van de hoogte en de helft van de breedte) van de sensor gebruikt dan wordt het

$$
M = \frac{\text{sensorhoogte}\text{(}\text{ of breedte}\text{)}}{\text{2}\text{∙}\text{objecthoogte}\text{(}\text{of breedte}\text{)}}
$$

Bijvoorbeeld:

- Sensorbreedte = 12 mm

- Objectbreedte = 100 mm

$$
M = \frac{12}{2 \bullet 100} = 0,06
$$

### Kies de voorwerpsafstand/werkafstand

Wat volgens de lenswet de **voorwerpsafstand** heet (afstand lens–object), wordt bij camera’s de **werkafstand** (working distance) genoemd. (Bij camera’s wordt de voorwerpsafstand gedefinieerd als de afstand van het object tot de beeldsensor) Deze wordt vaak bepaald door:

- beschikbare ruimte

- mechanische beperkingen

### Bereken de beeldafstand

Als de voorwerpsafstand en de gewenste vergroting bekend zijn, dan kan ook de beeldafstand uitgerekend worden (de afstand tussen lens en sensor die een scherp beeld op zou moeten leveren). De relatie tussen vergroting, voorwerpsafstand $v\ $en beeldafstand $b$ is eerder vastgesteld als:

$$
M = \frac{b}{v}
$$

Dus:

$$
b = M \cdot v
$$

### Bepaal de brandpuntsafstand

Als voorwerpsafstand en beeldafstand bekend zijn, dan kun je de gewenste brandpuntsafstand die de lens zou moeten hebben, berekenen met de lensformule:

$$
\frac{1}{f} = \frac{1}{b} + \frac{1}{v}
$$

### Kies een lens

Selecteer een lens met een brandpuntsafstand die **zo dicht mogelijk**, maar onder de berekende waarde ligt. Nu zijn lenzen te krijgen in bepaalde standaardwaarden voor de brandpuntsafstand (er zijn uiteraard ook afwijkende lenzen te krijgen). Die standaardwaarden zijn bijv. 4, 6, 8, 12, 16, 22, 25, 35 en 50 mm. Vanwege verkrijgbaarheid is het handig om aan deze standaardwaarden vast te houden

Bijvoorbeeld:

- berekend: 16,8 mm  
  → kies dus: **16 mm**

Verder dien je een lens te kiezen die een even grote of grotere beeldcirkel (image circle) heeft dan de diagonaal van de beeldsensor. Heb je een beeldsensor van 1” dan moet je lens dus ook een beeldcirkel hebben van minimaal 1”.

### Herbereken met de echte lens

Omdat je een standaard brandpuntsafstand kiest en niet de berekende brandpuntsafstand hebt, zul je de beeldafstand opnieuw moeten berekenen. De voorwerpafstand heb je immers al gekozen (overigens zou je die ook aan kunnen passen). Omdat de beeldafstand aangepast wordt, verandert ook de vergroting. Deze moet je dus ook opnieuw berekenen. Dus

1.  Bereken opnieuw:

    - beeldafstand $b$

    - vergroting $M$

2.  Controleer:

    - past het hele object nog in beeld? Bereken de Field of View (FOV). Dit moet groter zijn dan het voorwerp

    - is de resolutie nog voldoende (≥ 3 pixels per detail)?

    - Is de beeldafstand te realiseren met de lens en de scherpstelring?

Dit laatste heeft te maken met het feit dat een lens een scherpstelring heeft waarmee de beeldafstand beperkt aangepast kan worden (brandpuntsafstand + hooguit een paar mm)

- Lenzen hebben een **minimale focusafstand**

- En een beperkt bereik rond de nominale back-focus (afstand tussen lens en beeldsensor) met de scherpstelring

→ niet haalbaar:

- andere brandpuntsafstand kiezen

- Spacer (tussenringen) toepassen

- werkafstand aanpassen

### Controleer de MTF van de lens

Nu vastgesteld is dat de sensor in staat is om het beeld met de juiste resolutie weer te geven, moet nog eens kritisch naar de lens gekeken worden. Elke lens heeft een aantal afwijkingen. Deze hebben te maken met het feit dat een lens gebruik maakt van breking van licht en deze afhankelijk is van golflengte (kleur van licht), de hoek van inval op de lens een rol speelt e.d. Nu is het natuurlijk niet gewenst dat de lensafwijkingen het onmogelijk maken om de gewenste details te zien. Daarom moet vastgesteld worden of de lens wel voldoende kwaliteit heeft. Hiervoor wordt de MTF gebruikt.

**MTF (Modulation Transfer Function)** beschrijft hoe goed een lens contrast overbrengt bij verschillende detailgroottes. Hiervoor wordt een patroon van witte en zwarte lijnen gebruikt als te inspecteren voorwerp. Dit contrast in het voorwerp is dan 100%. In het beeld zal het contrast dan minder zijn. Hoe smaller de lijntjes in het patroon (van het voorwerp), hoe kleiner het contrast zal zijn in het beeld. Hoe smal de lijntjes zijn (in het aangeboden patroon) wordt uitgedrukt in lijnparen per mm (lp/mm). Het verloop van contrast als functie van het aantal lp/mm vormt de MTF. Dit wordt meestal grafisch weergegeven. Deze MTF is niet constant over de gehele lens, meer naar de randen wordt deze kleiner dan meer in het centrum van de lens.

<img src="../../images/lu1_reader/selectie_image1.png" width="582px" alt="figuur"/>

<img src="../../images/lu1_reader/selectie_image2.png" width="449px" alt="figuur"/>

Fig.1: MTF, contrast bij bepaalde lijndikte/ruimtelijke frequentie

**Hoe lees je een MTF-grafiek?**

- X-as → ruimtelijke frequentie (lp/mm)

- Y-as → contrast (0–1 of 0–100%)

Bijvoorbeeld:

- 50 lp/mm → ca. 0,9 (90% contrast)

Wat de lens voor de toepassing moet bieden is een **minimale contrastwaarde bij de details die je met de camera wilt zien**. In machine vision wordt voor de minimale contrastwaarde uitgegaan van 30% (met als kanttekening dat 20% ook nog als detecteerbaar wordt gezien) bij de detailgrootte. Aangezien het aantal pixels direct aan de detailgrootte opgehangen was, kunnen we de pixel-afmetingen rechtstreeks koppelen aan het aantal lp/mm:

$$
\text{lp/mm} \approx \frac{1}{2 \cdot \text{pixel~pitch}}
$$

De pixel-pitch is de steek tussen de pixels, maar er mag aangenomen worden dat deze gelijk is aan de pixel-grootte (pixels liggen tegen elkaar aan).

Deze ruimtelijke frequentie $\text{lp/mm} = \frac{1}{2 \cdot \text{pixel~pitch}}$ noemt men de **Nyquist-frequentie**

bijvoorbeeld:

- Pixelgrootte = 3,45 µm = 0,00345 mm

$$
\approx \frac{1}{2 \cdot 0,00345} \approx 145\text{~lp/mm}
$$

De lens moet dus rond deze frequentie liefst nog minimaal 30% voldoende contrast hebben.

Mocht het net niet voldoen, dan kan instellen van het diafragma nog enige uitkomst bieden. Dit is in fig.2. getoond.

<img src="../../images/lu1_reader/selectie_image3.png" width="513px" alt="figuur"/>

Fig.2.: Invloed van diafragma op contrast

## Samenvatting van de werkwijze

**Stap 1: Bepaal kleinste detail**  
↓  
**Stap 2: Neem ≥ 3 pixels per detail**  
↓  
**Stap 3: Bereken benodigde resolutie (px) en kies de camera (sensor)**  
↓  
**Stap 4: Bereken vergroting (M = sensor / object of M=sensor/(2\*object))**  
↓  
**Stap 5: Kies werkafstand (v) (als deze te kiezen valt en niet gegeven is)**  
↓  
**Stap 6: Bereken beeldafstand (b = M·v)**  
↓  
**Stap 7: Bereken brandpuntsafstand (lensformule)** en k**ies dichtstbijzijnde lens**  
↓  
**Stap 8: Herbereken met gekozen lens**

- Bereken nieuwe beeldafstand (b)

- Bereken nieuwe vergroting (M)

**Stap 9: Controleer scherpstelbaarheid**

- Ligt de berekende voorwerpsafstand binnen het scherpstelbereik van de lens?

- Kan de lens mechanisch scherpstellen op deze afstand (via scherpstelring)?

- Zo nee, dan moet je

> 1\. een lens met een andere brandpuntsafstand kiezen
>
> 2\. of de werkafstand aanpassen
>
> 3\. of een spacer (tussenring) tussen lens en camera plaatsen

**Stap 10: Controleer beeldveld**

- Past het object volledig in beeld?  
  → nee: andere lens/ afstand  
  → ja: verder

↓

**Stap 11: Controleer resolutie**

- ≥ 3 pixels per detail?  
  → nee: andere sensor/lens  
  → ja: verder

**Stap 12: Controleer MTF van de lens**

- Bepaal benodigde frequentie:

$$
lp/mm \approx \frac{1}{2 \cdot \text{pixel~pitch}}
$$

- Check MTF bij deze waarde

Vuistregel:

- ≥ 30% → goed

- 20–30% → grensgebied

- \< 20% → ongeschikt

↓

**✅ Eindbeslissing**

**Stap 13: Systeem geschikt**

- Object past in beeld

- Resolutie klopt

- Lens kan scherpstellen

- MTF voldoende

## Concreet rekenvoorbeeld (van A tot Z)

We willen een object gaan inspecteren waarbij ook afmetingen gemeten moeten worden. Daarom gaan we uit dat alleen het centrale kwart van het beeld hiervoor gebruikt kan worden.

**Gegeven:**

- Objectgrootte: **60 mm × 40 mm**

- Kleinste detail: **0,1 mm**

- Werkafstand (gekozen): **300 mm**

**Stap 1 was dus al gegeven**

**Stap 2: Pixels per detail**

$$
0,1\text{~mm}/3 = 0,033\text{~mm/pixel}
$$

**Stap 3: Benodigde resolutie**

Horizontaal:

$$
2 \bullet 60 \bullet 3/0.1 = 3600\text{~pixels}
$$

Verticaal:

$$
2 \bullet 40 \bullet 3/0,1 = 2400\text{~pixels}
$$

Conclusie:  
Je moet dus een camera met een sensor die minimaal 3600 pixels horizontaal heeft en minimaal 2400 pixels verticaal

➡ Kies bijvoorbeeld een camera die een sensor heeft met **4096 × 3072** pixels

Deze sensor heeft pixels van 3.2x3.2 µm en heeft een breedte van 13,2 mm en een hoogte van 9.9 mm

**Stap 4: Vergroting**

Sensorbreedte = 13.2 mm  
Object = 60 mm

$$
M = 13.2/(2 \bullet 60) = 0.11
$$

**Stap 5, de werkafstand bepalen, was dus al gegeven**

**Stap 6: Beeldafstand**

$$
b = M \cdot v = 0,11 \cdot 250 = 27.5\text{~mm}
$$

**Stap 7: Brandpuntsafstand en keuze van de lens**

$$
\frac{1}{f} = \frac{1}{250} + \frac{1}{27.5}
$$

$$
f \approx 25\text{~mm}
$$

 Kies bijv: **22 mm lens**

**Stap 8: Herberekenen met 22 mm de beeldafstand en de vergroting**

Nieuwe beeldafstand:

$$
\frac{1}{22} = \frac{1}{250} + \frac{1}{b}
$$

→ $b \approx 24.1\ $mm

**Stap 9: Controleer scherpstelbaarheid**

Nu moet je checken of dit mogelijk is met de scherpstelring (kan normaal de afstand tussen sensor en lens, de beeldafstand een paar mm aanpassen). Zo niet dan kun je een spacer (tussenringen) toepassen, maar natuurlijk zou je ook de werkafstand kunnen vergroten (als de applicatie het toelaat. We gaan er even vanuit dat eventueel met tussenring de beeldafstand van b=24.1 mm ingesteld kan worden

Nieuwe vergroting:

$$
M = 24.1/250 = 0,0964
$$

**Stap 10: Controle beeldveld (FOV) met nieuwe vergroting**

$$
\text{beeldveld} = \frac{\text{sensor}}{M}
$$

$$
13.2/0,0964 \approx 137\text{~mm}
$$

Object (60 mm) past ruim 2 keer binnen de sensorgrootte

**Stap 11 Check resolutie**

$$
\frac{137\ mm}{4096} = 0.033\ mm
$$

Dit was gewenste resolutie, dus ook die voldoet (kleinste detail/3)

**Stap 12: MTF check**

Pixel pitch = 3,2 µm

$$
lp/mm \approx \frac{1}{2 \cdot 0,0032} \approx 156
$$

Check MTF bij **~156 lp/mm**

**Vuistregel:**

- ≥ 30% → goed

- ≥ 20% → minimum

Als bijv. gegeven is dat bij 180 lp/mm de MTF 30% bedraagt, dan is het geschikt

**Stap 13: Systeem voldoet**

## Oefenopgaven

### Oefenopgave 1 – Algemene inspectie 

Men wil een plateau met een camerasysteem in beeld brengen, er hoeven geen nauwkeurige metingen aan verricht te worden, maar men wil wel kleine details kunnen waarnemen

**Gegeven:**

- Object: **80 × 50 mm**

- Kleinste detail: **0,12 mm**

- Werkafstand: **230 mm**

**Vraag:** Welke combinatie (camera + lens) voldoet aan:

- ≥ 3 pixels per detail

- object volledig in beeld

- scherpstelbaar

- MTF ≥ 30%

Hiervoor heb je de keuze uit de volgende 3 camera’s:

| **Camera** | **Resolutie** | **Sensorbreedte** | **Pixelgrootte** |
|------------|---------------|-------------------|------------------|
| A          | 1920 × 1200   | 6,6 mm            | 3,45 µm          |
| B          | 2448 × 2048   | 8,5 mm            | 3,45 µm          |
| C          | 4096 × 3000   | 12 mm             | 2,9 µm           |

En de volgende lenzen:

#### L1 – 12 mm

- brandpuntsafstand: 12 mm

- Scherpstelbereik: **1,5 mm**

**MTF:**

- 20 lp/mm → 0,85

- 50 lp/mm → 0,60

- 100 lp/mm → 0,35

- 150 lp/mm → 0,20

#### L2 – 16 mm

- brandpuntsafstand: 16 mm

- Scherpstelbereik: **2 mm**

**MTF:**

- 20 lp/mm → 0,90

- 50 lp/mm → 0,75

- 100 lp/mm → 0,55

- 150 lp/mm → 0,40

- 

#### L3 – 25 mm

- brandpuntsafstand: 25 mm

- Scherpstelbereik: **3 mm**

**MTF:**

- 20 lp/mm → 0,95

- 50 lp/mm → 0,85

- 100 lp/mm → 0,70

- 150 lp/mm → 0,55

- 200 lp/mm → 0,45

### Oefenopgave 2 – Kleine details 

**Gegeven:**

- Object: **40 × 30 mm**

- Kleinste detail: **0,02 mm**

- Werkafstand: **150 mm**

**Vraag:**

- Is er een combinatie geschikt, en zo ja, welke?

Hiervoor heb je de keuze uit de volgende 3 camera’s:

| **Camera** | **Resolutie** | **Sensorbreedte** | **Pixelgrootte** |
|------------|---------------|-------------------|------------------|
| A          | 1920 × 1200   | 7,4 mm            | 3,45 µm          |
| B          | 4096 × 3000   | 12 mm             | 2,4 µm           |
| C          | 2448 × 2048   | 8,5 mm            | 3,45 µm          |

En de volgende lenzen

#### L1 – 8 mm

- brandpuntsafstand: 8 mm

- Scherpstelbereik: **1 mm**

**MTF:**

- 20 lp/mm → 0,70

- 50 lp/mm → 0,45

- 100 lp/mm → 0,20

- 200 lp/mm → 0,10

#### L2 – 16 mm

- brandpuntsafstand: 16 mm

- Scherpstelbereik: **2 mm**

**MTF:**

- 20 lp/mm → 0,90

- 50 lp/mm → 0,70

- 100 lp/mm → 0,45

- 200 lp/mm → 0,25

#### L3 – 35 mm

- brandpuntsafstand: 35 mm

- Scherpstelbereik: **4 mm**

**MTF:**

- 20 lp/mm → 0,95

- 50 lp/mm → 0,85

- 100 lp/mm → 0,70

- 200 lp/mm → 0,50

**  
**

### Oefenopgave 3 – Groot object

**Gegeven:**

- Object: **200 × 120 mm**

- Kleinste detail: **0,2 mm**

- Werkafstand: **700 mm**

**Vraag:** Welke combinatie geeft:

- voldoende beeldveld

- voldoende resolutie

- goede MTF

Je hebt de keuze uit de volgende 3 camera’s:

| **Camera** | **Resolutie** | **Sensorbreedte** | **Pixelgrootte** |
|------------|---------------|-------------------|------------------|
| A          | 1920 × 1200   | 6,6 mm            | 3,45 µm          |
| B          | 2448 × 2048   | 8,5 mm            | 3,45 µm          |
| C          | 4096 × 3000   | 12 mm             | 2,9 µm           |

En de volgende 3 lenzen

#### L1 – 25 mm

- brandpuntsafstand: 25 mm

- Scherpstelbereik: **2 mm**

**MTF:**

- 20 lp/mm → 0,90

- 50 lp/mm → 0,65

- 100 lp/mm → 0,40

- 150 lp/mm → 0,25

#### L2 – 35 mm

- brandpuntsafstand: 35 mm

- Scherpstelbereik: **3 mm**

**MTF:**

- 20 lp/mm → 0,95

- 50 lp/mm → 0,85

- 100 lp/mm → 0,65

- 150 lp/mm → 0,50

- 200 lp/mm → 0,40

#### L3 – 50 mm

- brandpuntsafstand: 50 mm

- Scherpstelbereik: **4 mm**

**MTF:**

- 20 lp/mm → 0,98

- 50 lp/mm → 0,85

- 100 lp/mm → 0,70

- 150 lp/mm → 0,55

## Uitwerkingen

### Opgave 1 – Algemene inspectie

**Gegeven**

- Object: **80 mm × 60 mm**

- Kleinste detail: **0,12 mm**

- Werkafstand: **230 mm**

**Vraag**

Kies een camera + lens die voldoet aan:

- ≥ 3 px/detail

- volledig beeld

- scherpstelbaar

- MTF ≥ 30%

Vanuit resolutie volgt dat 0.04mm/pixel

Dat betekent op voor 80 mm 2000 pixels en voor 50 mm 1250 pixels; Camera B zou dan voldoen.

Om die 80 mm op 8.5 mm af te beelden is dan $M = \frac{8.5}{80} = 0.0106$ nodig

De beeldafstand wordt dan berekend via $\frac{b}{v} = \frac{b}{230} = 0.106$ , en levert b=24.4

Via de lenswet volgt dan f=22, maar die zit er helaas niet bij. We kiezen daarom f=16 mm

Uit de gekozen lens volgt dat b=17.2 mm en dat valt binnen het scherptelbereik van de lens (2 mm)

Deze lens moet om de resolutie van de sensor volledig te benutten bij 145 LP/mm een contrast van 40% hebben en voldoet wat dat betreft.

De controle of alles klopt:

De vergroting $M = \frac{17.2}{230} = 0.075$. Het beeldveld wordt dan 8.5/0.075= 113 mm horizontaal, wat voldoende is en $2000 \bullet \frac{0.00345}{0.075} = 92\ mm$ verticaal wat ook ruim voldoende is.

De resolutie voldoet echter niet:$\frac{0.00345}{0.075} = 0.05\ mm/pixel$ waar 0.04 mm/pixel gewenst was

We gaan dus door naar camera C 4096x3000 12 mm 2.4 µm pixels

$$
M = \frac{12}{80} = 0.15
$$

$$
b = 0.15 \bullet v = 0.15 \bullet 230 = 34.5
$$

$$
f = 30\ ideaal\ gezien
$$

We nemen f=25 mm, qua contrast voldoet deze: bij 172 LP/mm moet deze meer dan 30% contrast hebben, en bij 200 heeft de lens nog 40%. Qua scherpstelbaarheid voldoet de lens ook: $b = 28\ mm$

Controle op beeldveld horizontaal en verticaal:

$$
M = \frac{28}{230} = 0.122
$$

Beeldveld horizontaal $4096 \bullet \frac{0.0029}{0.122} = 97\ mm$

Beeldveld verticaal $300 \bullet \frac{0.0029}{0.122} = 71\ mm$

Resolutie: 0.023 mm/pixel wat ook ruim voldoende is

#### Oplossing: Camera C + L3 (25 mm)

### Opgave 2 – Hoge resolutie 

**Gegeven**

- Object: **40 × 30 mm**

- Detail: **0,02 mm**

- Werkafstand: **150 mm**

#### Resolutie:

$$
\frac{40}{0,02} \times 3 = 6000\text{~px}
$$

Geen camera haalt dit!

#### Conclusie: geen oplossing mogelijk

### Opgave 3 – Groot object 

**Gegeven**

- Object: **200 × 120 mm**

- Detail: **0,2 mm**

- Werkafstand: **700 mm**

**Vraag**

- Kies een werkende combinatie

- Onderbouw keuze

#### Uitkomst

##### Resolutie:

$$
3000px \rightarrow CameraC
$$

##### Vergroting:

$$
M = 12/200 = 0,06
$$

##### Beeldafstand:

$$
b = 42\ mm
$$

##### Lenskeuze: f= 39.6 ideaal

- 35 mm keuze

##### Check:

- b ≈ 38 mm 35 mm+3 mm kan dus

- M=0.054

- beeldveld ≈ 221 mm horizontaal, 160 mm verticaal, voldoet dus

- MTF ≈ 0,40

#### Oplossing: Camera C + L2 (35 mm)
