# 4. Hoe werkt een digitale camera

In dit stuk wordt ingegaan hoe een digitale camera werkt, en dan met name de sensor die gebruikt wordt in de camera. De keuze van de sensor/camera bepaalt met name de snelheid en in hoge mate de nauwkeurigheid waarmee voorwerpen geïnspecteerd kunnen worden. Er wordt eerst behandeld wat een digitale camera doet , vervolgens wordt ingegaan op de werkingsprincipes van de sensoren.

## Procesbeschrijving

Een digitale camera zet invallend licht om in digitale beelddata. De kern van dit proces is de **beeldsensor**, die bestaat uit een matrix van lichtgevoelige elementen: **pixels**.

Elke pixel zet licht om in een elektrisch signaal. Deze signalen worden vervolgens uitgelezen, versterkt en omgezet naar digitale waarden.

<img src="../../images/lu1_reader/camera_image1.png" width="604px" alt="figuur"/>

Fig.1: Proces dat een digitale camera uitvoert

## Werkingsprincipe sensoren

Er zijn twee belangrijke sensortypen:

1.  CCD-sensoren

2.  CMOS-sensoren

In beide typen worden ruwweg hetzelfde proces uitgevoerd, maar de manier waarop is net iets anders. Het proces is in onderstaande figuur weergegeven

<img src="../../images/lu1_reader/camera_image2.png" width="604px" alt="figuur"/>

### CCD (Charge-Coupled Device)

Een CCD-sensor zet licht om in elektrische lading en leest de spanning die het gevolg is van deze lading vervolgens seriëel uit. Dit volgt een bepaald proces:

**Stap voor stap:**

1.  **Lichtinval**  
    Fotonen vallen op de pixels (fotodiodes) van de sensor.

2.  **Ladingopbouw**  
    Elke pixel zet het invallende licht om in een elektrische lading.  
    Hoe meer licht → hoe meer lading wordt opgebouwd.

3.  **Opslag per pixel**  
    De lading blijft tijdelijk opgeslagen in elke pixel gedurende de belichtingstijd.

4.  **Transport van lading (charge transfer)**  
    Na de belichting worden de ladingen rij voor rij doorgeschoven over de chip, als een soort “emmerketting” (bucket brigade).

5.  **Uitlezing**  
    De lading komt uiteindelijk bij een uitleesregister en wordt daar omgezet in een spanningssignaal.

6.  **Digitalisatie**  
    Dit analoge signaal wordt via een ADC omgezet naar digitale waarden (pixels in het beeld).

<img src="../../images/lu1_reader/camera_image3.png" width="604px" alt="figuur"/>

Alle pixels worden via dezelfde uitleesketen verwerkt, waardoor de beeldkwaliteit zeer uniform is. Het nadeel is dat vanwege het seriële karakter de uitlezing relatief traag is.

### CMOS (Complementary Metal-Oxide Semiconductor)

Elke pixel bestaat uit een fotodiode die direct een spanning afgeeft. Elke pixel heeft een eigen versterker en schakeling. Dit zorgt ervoor dat pixels individueel (parallel) uitgelezen kunnen worden.

**Stap voor stap:**

1.  **Lichtinval  
    **Fotonen vallen op de pixels (fotodiodes).

2.  **Ladingopbouw  
    **Elke pixel zet licht om in een elektrische lading.  
    Meer licht → meer lading.

3.  **Versterking in de pixel  
    **In tegenstelling tot CCD heeft elke pixel een eigen versterker en schakeling.

4.  **Uitlezing per pixel  
    **Pixels worden individueel (en vaak parallel) uitgelezen, rij voor rij.

5.  **Digitalisatie  
    **Het signaal wordt per pixel (of per kolom) omgezet naar digitale waarden via een ADC.

CMOS-sensoren hebben een lager energieverbruik dan CCD-sensoren. Daarnaast zijn ze sneller en goedkoper. In het verleden waren CCD-sensoren nauwkeuriger dan CMOS-sensoren (minder ruis). Moderne CMOS-sensoren hebben echter een vergelijkbare kwaliteit als CCD-sensoren.

Daarom is CMOS tegenwoordig de standaard in machine vision en industriële camera’s.

## Sensorafmetingen en sensorresolutie

Sensoren kunnen een aantal verschillende standaardmaten hebben. De meest voorkomende formaten zijn

- 1/3"

- 1/2.5"

- 1/2"

- 1/1.8"

- 2/3"

- 1"

Deze veel voorkomende standaardmaten en de afmetingen van de sensoren zijn ook in de onderstaande figuur weergegeven.

> <img src="../../images/lu1_reader/camera_image4.png" width="604px" alt="figuur"/>
>
> Fig. Veel voorkomende sensorafmetingen

Op deze sensoren ligt dus een raster aan pixels. Elke pixel geeft een waargenomen lichtintensiteit weer. Het kleinste verschil dat de sensor kan waarnemen (ruimtelijk gezien, dus qua voorwerpspunten) is gebonden aan 1 pixel (is 1 pixel). De resolutie, het onderscheidend vermogen van de sensor hangt dus samen met het aantal pixels dat op de sensor aanwezig is. Het totale aantal pixels is het product van het aantal rijen en kolommen pixels van de sensor. Als voorbeeld:

- Resolutie = aantal pixels (bijv. 1920 × 1200)

Het aantal pixels hangt bij een gegeven sensor natuurlijk samen met de grootte van elke pixel. Deze pixelgrootte wordt ook wel de pixel pitch genoemd (eigenlijk is dat de steek tussen de pixels, maar aangezien de pixels tegen elkaar aanliggen, komt dat op hetzelfde neer). De fysieke grootte van een pixel (bijv. 3.45 µm, 4.5 μm en 5 μm zijn veel voorkomende waarden en meestal zijn de pixels vierkant) bepaalt de gevoeligheid. Grote pixels vangen meer licht op, hebben dus minder last van ruis maar geven een lagere resolutie, kleine → hogere resolutie → minder licht per pixel

Er is dus altijd een afweging tussen resolutie en lichtgevoeligheid.

## Monochroom vs. kleur

Camera’s en sensoren kunnen monochroom zijn of kleuren kunnen detecteren. Monochrome sensoren meten alleen de lichtintensiteit en maken geen onderscheid naar kleur. Kleursensoren meten de intensiteit van 3 verschillende kleuren.

Beide werken eigenlijk met dezelfde sensoren/pixels, maar bij de kleurensensoren is voor elke pixel een kleurfilter geplaatst dat rood, groen of blauw licht doorlaat. Bij een kleursensor meet elke pixel de intensiteit van 1 kleur licht. Toch geeft zo een sensor per pixel voor 3 kleuren (rood, groen en blauw) een intensiteit weer. De kleuren die de pixel niet meet, worden geschat/berekend op basis van de waarden van omliggende pixels (dit noemt men demosaicing)

De meest gangbare verdeling van kleurfilters, is het zogenaamde Bayer-patroon. Dit patroon is in onderstaande figuur weergegeven.

<img src="../../images/lu1_reader/camera_image5.png" width="138px" alt="figuur"/>

Fig.: Bayer-patroon van kleurfilters op de pixels

De keuze voor een monochroom of juist een kleurcamera/sensor is weer afhankelijk van de toepassing, en moet door de gebruiker zelf bepaald worden.

(Overigens zijn er ook infraroodcamera’s/sensoren die alleen gevoelig zijn voor infrarode straling, deze hebben dan een infrarood-filter)

## Belichtingstijd, shutters en pixel binning

De belichtingstijd bepaalt hoe lang licht wordt verzameld, dus hoe lang lading wordt opgebouwd in de pixels van de sensor. De keuze voor een korte of juist een langere belichtingstijd is afhankelijk van datgene wat je wilt waarnemen. Bij een korte belichtingstijd, valt er dus minder lang licht op de sensor en krijg je dan ook een minder helder beeld. Als het voorwerp (een klein beetje) beweegt, zorgt een korte belichtingstijd ervoor dat er minder bewegingsonscherpte ontstaat. Bij een langere belichtingstijd krijg je dus een helderder beeld, maar bij beweging van het voorwerp meer kans op bewegingsonscherpte.

De benodigde belichtingstijd heeft een direct verband met de gekozen belichting en de grootte van de pixels in de sensor. Het hebben van grotere pixels betekent meer licht per tijdseenheid en dus kortere belichting mogelijk bij dezelfde helderheid. Hierop aansluitend als de aangebrachte belichting sterker is, dan kan met een kortere belichtingstijd dezelfde helderheid in het beeld bereikt worden.

De belichtingstijd/exposure time wordt ook wel als “sluitertijd” of “shutter time” aangeduid. Dit heeft een historische oorsprong. In oude (niet-digitale) camera’s werd de belichting met een mechanische sluiter geregeld. Bij digitale camera’s wordt het echter elektronisch geregeld.

Hierin zijn weer twee vormen te zien:

- Rolling shutter

- Global shutter

Bij een rolling shutter wordt de belichting van de sensor rij na rij gedaan. Het totale beeld van de sensor wordt dus niet op hetzelfde moment verkregen. Er wordt steeds 1 rij belicht en daarna uitgelezen en daarna de volgende.

<img src="../../images/lu1_reader/camera_image6.png" width="604px" alt="figuur"/>

Fig. : werking rolling shutter

Als het voorwerp dat je in beeld brengt, niet beweegt, is dit geen probleem. Als het echter wel beweegt, dan krijg je het soort effecten als in de onderstaande figuur.

<img src="../../images/lu1_reader/camera_image7.png" width="604px" alt="figuur"/>

Fig. : effecten van beweging op het beeld van een sensor met rolling shutter

Dit soort problemen heb je niet (of in ieder geval minder)bij het gebruik van een global shutter. Bij een global shutter worden alle pixels tegelijkertijd belicht. En vervolgens uitgelezen. Voor het verschil in effect is hieronder hetzelfde beeld met een global shutter getoond.

<img src="../../images/lu1_reader/camera_image8.png" width="604px" alt="figuur"/>

Fig. : Zelfde objecten maar dan gemaakt met een global shutter

Als je een bepaalde sensor hebt, dan ligt natuurlijk de grootte van de pixels en de gevoeligheid vast. Veel (CMOS-) sensoren bieden de mogelijkheid van **Pixel binning** Hierbij wordt het signaal van meerdere pixels bij elkaar opgeteld, en de gevoeligheid vergroot/de ruis verlaagd ten koste van de resolutie.

Bijvoorbeeld 2×2 pixels → 1 “superpixel”

- Meer licht per pixel

- Minder ruis

- Hogere gevoeligheid

<!-- -->

- Lagere resolutie

Dit wordt vaak gebruikt bij slechte lichtomstandigheden.

## Interfaces: mechanisch, data en data-overdracht

De camera heeft verschillende interfaces. Zo moet allereerst een lens gemonteerd kunnen worden op de camera. Daarnaast moet de data in een bepaald formaat aangeboden kunnen worden, en moet die data ook overgedragen kunnen worden aan een bovenliggend systeem (een lap-top bijvoorbeeld)

### Lensmontages (mechanisch)

Hoewel de lens buiten beschouwing blijft, is de aansluiting relevant. Een lens moet uiteraard aangesloten kunnen worden op de gekozen camera. De twee meest voorkomende aansluitingen zijn

- C-mount

- F-mount

Hierbij zijn 2 zaken van belang, namelijk

- Kun je de lens überhaupt op de camera schroeven/monteren?

- De flensafstand, dit is de afstand tussen lens en sensor en dus de beeldafstand

**C-mount**

- Schroefdraad: 1”–32 UNF

- Flange distance: 17.526 mm

- Veel gebruikt in machine vision

**F-mount (bijv. Nikon)**

- Grotere flange distance (~46.5 mm)

- Veel gebruikt in fotografie

Andere mounts:

- CS-mount heeft een kortere flensafstand dan de C-mount, maar heeft verder dezelfde interface. Je kunt een C-mount lens wel op een CS-camera schroeven, maar dan moet je een tussenring toevoegen, omdat de lens ontworpen is voor een grotere beeldafstand. Een CS-lens kun je ook op een C-mount camera schroeven, maar de beeldafstand verkleinen is niet (eenvoudig) op te lossen.

- M12 (board cameras Dit is Meestal gebruikt voor kleinere, embedded camera’s

### Dataformaten

De sensor kan data in verschillende vormen leveren. Het meest gebruikte in machine vision is echter de RAW-data. Dit geeft voor elke pixel gewoon de lichtintensiteitswaarde (dus geen demosaicing toegepast) in, afhankelijk van de sensor, 8, 10, 12 of 16 bit resolutie.

Er zijn nog andere zoals RGB, of BRG waarin wel demosaicing is toegepast of YUV/YCbCr. Wat het nadeel hiervan is, dat de interpolatie die gebruikt wordt om de aanvullende kleuren te krijgen (die dus niet door die pixel gemeten worden) al in de sensor plaatsvindt. Deze informatie moet ook overgedragen worden. De hoeveelheid data die een image sensor produceert is echter nogal groot. De plaatselijke verwerking is normaal gesproken geen probleem, maar de data overdragen wel.

Met RAW wordt alle data overgedragen, is de hoeveelheid data kleiner, en kan op de overgedragen data alsnog demosaicing worden toegepast. Gebruik van RAW-data maakt het voor de gebruiker in de regel flexibeler.

Voor metingen wordt daarom meestal RAW gebruikt.

### data-overdracht 

Het is in de vorige paragraaf al aan de orde gekomen. De hoeveelheid data die image sensoren genereren is groot en die moet overgedragen kunnen worden. Veelgebruikte interfaces zijn

- GigE (Ethernet)

- USB3

- Camera Link

- CoaXPress

Vaak heb je geen keuze en is die door de camerafabrikant al gemaakt. Hij heeft een interface gekozen die de door hem aangeboden camera in staat stelt om aan de afgegeven specificaties te voldoen. Dit kan gaan over frame-rate, kabellengte, en eventueel real-time gedrag.

Bij de keuze van de camera moet je er echter wel rekening mee houden, dat jouw hardware ook dezelfde interface heeft als de camera.
