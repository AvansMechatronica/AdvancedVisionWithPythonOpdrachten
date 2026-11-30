# 1. Machine vision: inleiding

## Inleiding

Machine vision (ook wel industriële beeldverwerking genoemd) is een technologie waarmee computers visuele informatie uit beelden kunnen interpreteren en analyseren. Het wordt veel toegepast in industrieën zoals productie, logistiek en kwaliteitscontrole om processen te automatiseren, fouten te detecteren en efficiëntie te verhogen.

Machine vision wordt veel gebruikt voor:

- Kwaliteitscontrole, bijvoorbeeld om defecten te detecteren op producten.

- Om objecten te lokaliseren en correct te positioneren voor robots.

- Barcodes, QR-codes en tekst (OCR) te lezen.

- Voor het detecteren van kleine defecten op oppervlakken (bijv. metaal of glas)

- ..

Voor elke toepassing zijn andere zaken van belang: men wil verschillende zaken detecteren/zien in verschillende belichtings- en omgevingssituaties.

Om een werkende toepassing te krijgen zal men de juiste hardware moeten selecteren om goede beelden te krijgen. Als men deze beelden heeft, zal via software de juiste informatie uit deze beelden gehaald moeten worden.

Hiervoor zijn veel algoritmes ontwikkeld en het is zaak om de/een juiste combinatie te vinden. Hierbij kan ook gebruik gemaakt worden van AI, wat steeds meer opkomt in dit vakgebied.

In deze module zal stilgestaan worden bij hoe je hardware selecteert op basis van hetgeen je wilt detecteren. Daarna zal ingegaan worden op hoe je de gewenste informatie uit een beeld kunt verkrijgen met bestaande algoritmes. Uiteindelijk zal dit uitgebreid worden met de inzet van AI, wat ons ertoe brengt om deze module Advanced Vision te noemen.

## Machine vision systeem

Een machine vision systeem bestaat in de basis uit vier essentiële onderdelen:

- Belichting

- Lens (optiek)

- Camera/beeldsensor

- Beeldverwerking

<img src="../../images/lu1_reader/inleiding_image1.png" width="516px" alt="figuur"/>

Fig.1.: opbouw van een machine vision systeem

Deze componenten werken nauw samen. De kwaliteit van het eindresultaat wordt bepaald door de zwakste schakel: een slecht gekozen belichting of lens kan zelfs met geavanceerde software geen goed resultaat opleveren. De eerste 3 blokken zijn in hardware, en zullen kort apart behandeld worden in een enkele paragraaf met sub paragrafen. De beeldverwerking is een software-implementatie en zal in een tweede paragraaf behandeld worden.

### Vision hardware

#### Belichting

Belichting is één van de belangrijkste onderdelen van een machine vision systeem. Het doel van belichting is om het object zo te verlichten dat relevante kenmerken (zoals randen, contrast of defecten) duidelijk zichtbaar worden.

Het juiste type belichting kan:

- Reflecties verminderen of juist benutten

- Contrast verhogen

- Specifieke details zichtbaar maken (bijv. krassen of reliëf)

Veelgebruikte vormen van belichting zijn:

- Directe belichting (front light)

- Donkerveldbelichting (dark field)

- Achtergrondverlichting (backlight)

- Diffuse belichting

De optimale vorm van belichting hangt sterk samen met de toepassing. Deze vormen van belichting zullen dus aan de orde komen bij het onderdeel “belichting”.

Een verkeerde belichting kan leiden tot ruis, slechte contrasten en onbetrouwbare detectie.

#### Lens (Optiek)

De lens bepaalt hoe het beeld op de sensor wordt geprojecteerd. Belangrijke eigenschappen van een lens zijn:

- Brandpuntsafstand (bepaalt gezichtsveld en vergroting)

- Scherpte en vervorming

- Lichtdoorlaat (diafragma)

De keuze van de juiste lens is essentieel om:

- Het gewenste gebied volledig in beeld te krijgen

- Vervorming te minimaliseren

- Voldoende detail (resolutie) te verkrijgen

Een verkeerde lens kan leiden tot onscherpe beelden, perspectiefvervorming of onvoldoende detail voor analyse.

#### Camera/Beeldsensor

De camera zet het optische beeld om in digitale data. De beeldsensor (bijvoorbeeld CMOS of CCD) bepaalt onder andere:

- Resolutie (aantal pixels)

- Gevoeligheid voor licht

- Snelheid (frames per seconde)

Belangrijke keuzes hierbij zijn:

- Resolutie passend bij de toepassing (bijv. kleine defecten detecteren)

- Kleur of monochroom

- Sluitertijd (voor bewegende objecten)

Een onvoldoende geschikte camera kan details missen of bewegingsonscherpte veroorzaken.

#### Afstemming van onderdelen

Het is niet echt mogelijk om de onderdelen los van elkaar te kiezen. De keuze van de sensor heeft invloed op de eisen die aan de lens gesteld moeten worden en omgekeerd. Belichting valt ook niet los te zien van sensor- en lenskeuze. Daarom zal een systematische aanpak gehanteerd worden om tot de juiste combinatie te komen.

### Vision software- Beeldverwerking

Beeldverwerking is het “brein” van het systeem. Hier worden algoritmes toegepast om informatie uit het beeld te halen, zoals:

- Randdetectie

- Objectherkenning

- Metingen (lengte, diameter, positie)

- Foutdetectie (bijv. krassen of ontbrekende onderdelen)

De beeldverwerking bepaalt uiteindelijk:

- Of een product goed of fout is

- Waar een object zich bevindt

- Welke actie moet worden uitgevoerd

Zonder goede beeldverwerking heeft zelfs een perfect beeld weinig waarde.

## AI in Machine Vision

Waar traditionele machine vision werkt met vaste regels en algoritmes, maakt kunstmatige intelligentie (AI) het mogelijk om systemen flexibeler te maken. Hoewel het hier uiteraard om software gaat, behandelen we dit toch even separaat.

Het wordt o.a. gebruikt voor:

- Foutdetectie

- Objectherkenning en classificatie

- Optical Character Recognition

- Vision-guided robotics

AI vervangt of ondersteunt de klassieke vison algoritmes.
