# 2. Belichting in machine vision

In dit stuk wordt belichting in de machine vision behandeld. Hierbij komen de meest gangbare vormen van belichting die daarin worden toegepast aan de orde. Ook wordt ingegaan op de eigenschappen en voor-en nadelen die de verschillende manieren van belichten met zich meebrengen. Om hiertoe te komen, wordt eerst ingegaan op wat licht is, wat de eigenschappen van licht zijn.

## Basisbegrip van licht en zijn eigenschappen 

In dit hoofdstuk wordt behandeld wat licht is, wat de eigenschappen van licht zijn en wat de rol van licht is bij het waarnemen van voorwerpen.

### Wat is licht

Licht is een vorm van elektromagnetische straling die zichtbaar is voor het menselijk oog. Het gedraagt zich als een golf en transporteert energie door de ruimte.

Het zichtbare deel van het elektromagnetisch spectrum ligt ongeveer tussen 400 nm (violet) en 700 nm (rood).

<img src="../../images/lu1_reader/belichting_image1.png" width="332px" alt="figuur"/>

Fig.1: Lichtgolf met golflengte λ

De golflengte λ bepaalt de kleur en Het zichtbare deel van het elektromagnetisch spectrum ligt ongeveer tussen 400 nm (violet) en 700 nm (rood).

<img src="../../images/lu1_reader/belichting_image2.png" width="455px" alt="figuur"/>

Fig.2: Zichtbaar licht, kleur en golflengte

Deze golf plant zich in een rechte lijn voort, vandaar dat we het ook wel hebben over lichtstralen. En deze worden dus ook gewoon als een rechte lijn getekend.

Wanneer licht een oppervlak raakt, dan worden deze lichtstralen gereflecteerd, geabsorbeerd of doorgelaten (of een combinatie hiervan). Dit is weergegeven in fig. 3. Hierin is de witte lijn de invallende lichtstraal. De groene pijl is de reflectie en de rode of de blauwe is het licht dat doorgelaten wordt.

<img src="../../images/lu1_reader/belichting_image3.png" width="276px" alt="figuur"/>

Fig. 3: Licht kan gereflecteerd, opgenomen of doorgelaten worden

Het gereflecteerde licht wordt weerkaatst onder dezelfde hoek als de invallende lichtstraal. Het licht dat geabsorbeerd wordt eindigt op/in het materiaal de energie wordt geabsorbeerd en de lichtstraal eindigt. Dat wordt aangegeven met het zwarte vlak. Onder en boven het zwarte vlak hebben we te maken met verschillende materialen/media, bijv. boven het zwarte vlak is het lucht, en onder het zwarte vlak is het glas. (Dit is maar een voorbeeld, het is niet gezegd dat het zo is). Deze bepalen samen hoe het licht wordt doorgelaten.

<span class="mark">  
</span>

### Breking

Bij het licht dat doorgelaten wordt, gebeurt iets wat men **breking** noemt. Wanneer licht van het ene medium naar het andere gaat (bijvoorbeeld van lucht naar glas), verandert de voortplantingssnelheid. Hierdoor verandert de richting van het licht: dit verschijnsel heet **breking**.

De mate waarin licht wordt afgebogen, wordt bepaald door de **brekingsindex (n)** van het materiaal. Deze is gedefinieerd als:

$$
n = \frac{c}{v}
$$

Waarbij:

- $c$= lichtsnelheid in vacuüm

- $v$= lichtsnelheid in het materiaal

Hoe hoger de brekingsindex, hoe sterker het licht wordt afgebogen.

Wanneer licht onder een hoek op een grensvlak valt, wordt de breking beschreven door de wet van Snellius:

$$
n_{1}\sin(\theta_{1}) = n_{2}\sin(\theta_{2})
$$

Hierin is n<sub>1</sub> de brekingsindex van het eerste medium, θ<sub>1</sub> is de hoek waaronder de straal van het eerste medium invalt op het tweede medium, n<sub>2</sub> is de brekingsindex van het tweede medium en θ<sub>2</sub> is de hoek waaronder de straal zich voorplant in het tweede medium. Je ziet dit weergegeven in fig.4.

<img src="../../images/lu1_reader/belichting_image4.png" width="281px" alt="figuur"/>

Fig.4: Breking van licht bij de overgang van lucht naar glas

De brekingsindex is niet constant, maar hangt af van de **golflengte van het licht**. Dit verschijnsel heet **dispersie**.

Kortgolvig licht (blauw) wordt meestal sterker gebroken dan langgolvig licht (rood). Daardoor worden verschillende kleuren onder verschillende hoeken afgebogen.

### Wit licht en kleur

Wit licht bestaat uit licht van meerdere golflengtes. Het is dus als het ware een mengsel van licht van verschillende kleuren. In herinnering brengend wat in de vorige paragraaf besproken is, krijgen die lichtstralen per kleur een andere breking als het licht overgaat van lucht naar glas.

Hiervan wordt gebruik gemaakt bij een zgn. prisma. Dit is een driehoekig stuk glas, waarmee een witte lichtbundel gesplitst kan worden in verschillende kleuren. Dit is weergegeven in Fig.5.

<img src="../../images/lu1_reader/belichting_image5.png" width="375px" alt="figuur"/>

Fig.5: Prisma en opsplitsing van wit licht in verschillende kleuren

### Optisch waarnemen van voorwerpen

Bij optisch waarnemen, gebruiken we licht om voorwerpen waar te nemen. In de vorige paragraaf is aan bod gekomen, dat als licht op een voorwerp valt, dit wordt doorgelaten, geabsorbeerd of gereflecteerd, of een combinatie hiervan. We kunnen objecten zien doordat licht op het object valt en vervolgens wordt gereflecteerd naar onze ogen (of naar een camera/sensor).

Bij reflectie kun je 2 hoofdvormen onderscheiden

- **Diffuse reflectie:** licht wordt in alle richtingen verstrooid

- **Spiegelende reflectie:** licht wordt in één richting teruggekaatst

Wat bepaalt nu of er spiegelende of diffuse reflectie optreedt? En hoe zit dat dan met wat in paragraaf 1 was gesteld, dat de hoek van reflectie gelijk is aan de hoek van inval? Hoe kan dan diffuse reflectie optreden? Dat komt doordat bij een oppervlak dat niet helemaal vlak is, ruw is, de hoek van inval voor elk punt net wat anders is en dus is de hoek van reflectie ook anders. Dit heeft als resultaat dat licht alle kanten op wordt gereflecteerd. Dit is getoond in fig.6.

<img src="../../images/lu1_reader/belichting_image6.png" width="512px" alt="figuur"/>

Fig.6 : diffuse reflectie

We kunnen een voorwerp dus zien/waarnemen door het gereflecteerd licht. Waardoor hebben voorwerpen die we zien dan kleur. Dat heeft te maken met het feit dat een voorwerp licht van de ene golflengte absorbeert, terwijl het licht van een andere golflengte reflecteert.

Voorbeelden:

- Rood object → reflecteert rood licht, absorbeert licht van een andere golflengte

- Zwart object → absorbeert bijna alles

- Wit object → reflecteert bijna alles

## Belichting van objecten

De manier waarop een object wordt belicht bepaalt hoe het wordt waargenomen. Zo kunnen we onderscheiden

- Richting van het licht → beïnvloedt schaduwen

- Intensiteit → te donker = ruis, te licht = overbelichting

- Hoek → bepaalt zichtbaarheid van details

- Uniformiteit → belangrijk voor consistente metingen

In machine vision is belichting vaak belangrijker dan de camera zelf. In machine vision wordt belichting gebruikt om contrast te maximaliseren en relevante kenmerken zichtbaar te maken. Slechte belichting kan datgene wat je in beeld wilt brengen volledig onzichtbaar maken. In de volgende paragrafen worden verschillende belichtingsvormen getoond en ingegaan op de keuze van de kleur van de belichting

### Belichtingsvormen

In deze paragraaf worden verschillende belichtingsconfiguraties getoond en kort een aantal toepassingen genoemd

#### Bright Field (frontale belichting)

- Licht en camera in dezelfde richting

- Veel gebruikt voor algemene inspectie

**Kenmerk:** weinig schaduw, egaal beeld

<img src="../../images/lu1_reader/belichting_image7.png" width="246px" alt="figuur"/>

Fig.7: Bright Field belichting

Een uitvoeringsvorm hiervan is de ringverlichting

- Licht rondom de lens

- Uniforme belichting

**Toepassing:** standaard inspectietaken

<img src="../../images/lu1_reader/belichting_image8.png" width="226px" alt="figuur"/>

Fig.11: Bright Field belichting

#### Dark Field (donkerveld)

- Licht onder een lage hoek

- Alleen verstrooid licht wordt gezien

**Toepassing:** krassen, stof en defecten zichtbaar maken (leverancier hiervan)

<img src="../../images/lu1_reader/belichting_image9.png" width="257px" alt="figuur"/>

Fig.8: Dark Field belichting

#### Backlight (achtergrondbelichting)

- Lichtbron achter het object

- Object wordt silhouet

**Voordeel:** zeer nauwkeurige randdetectie en metingen (

<img src="../../images/lu1_reader/belichting_image10.png" width="240px" alt="figuur"/>

Fig.9: Backlight

#### Diffuse dome belichting

- Licht komt vanuit alle richtingen

- Zeer gelijkmatige verlichting

**Voordeel:** minimaliseert reflecties en schaduwen  
**Ideaal voor:** glanzende of complexe oppervlakken

<img src="../../images/lu1_reader/belichting_image11.png" width="251px" alt="figuur"/>

Fig.10: Dome belichting

### De kleur van het licht

De kleur (golflengte) van het gebruikte licht heeft een grote invloed op hoe een object wordt waargenomen door een camera. Dit komt doordat materialen licht verschillend **reflecteren** en **absorberen** afhankelijk van de golflengte.

Door de juiste lichtkleur te kiezen, kan het contrast tussen een object en de achtergrond worden vergroot of kunnen specifieke kenmerken beter zichtbaar worden gemaakt. Een object is het best zichtbaar wanneer het licht reflecteert dat overeenkomt met zijn kleur, en de achtergrond dit licht minder reflecteert (of andersom).

Neem als voorbeeld eens een rood object dat op een wit oppervlak ligt. De waarneming verandert sterk afhankelijk van de kleur van de belichting:

**Rood licht**: Het rode object reflecteert het meeste licht en lijkt helder, maar het witte oppervlak reflecteert ook rood licht en is dus (bijna) even helder. Daarom is er weinig contrast tussen object en achtergrond.

**Groen licht:** Het rode object absorbeert groen licht en lijkt donker, maar het witte oppervlak reflecteert groen licht en is dus weer helder. Het resultaat geeft dus een hoog contrast waardoor het object goed zichtbaar is.

**Blauw licht**: Het rode object absorbeert blauw licht en is zeer donker, en et witte oppervlak reflecteert blauw licht en is dus helder. Het resultaat geeft dus een hoog contrast waardoor het object goed zichtbaar is.

<img src="../../images/lu1_reader/belichting_image12.png" width="426px" alt="figuur"/>

Fig.12: Belichting van een rood object met rood/groen/blauw licht en hoe dit qua intensiteit/contrast door een camera wordt waargenomen.

Nu is het niet zo dat de kleur alleen gekozen wordt o.b.v. de kleur van een object. Als illustratie hiervan zie je de invloed van verschillende kleuren op het beeld van het object in fig.13. Overigens zijn de beelden wel met een monochrome camera gemaakt (plat gezegd: zwart/wit, ziet alleen verschil in intensiteit van licht en geen onderscheid in kleur)

<img src="../../images/lu1_reader/belichting_image13.png" width="604px" alt="figuur"/>

Fig.13: belichting van eenzelfde object met verschillende kleuren

De keuze van de belichting hangt dus sterk samen met wat je wilt gaan zien/detecteren in een afbeelding.

Zo kun je complementaire **kleuren** gebruiken om contrast te verhogen (voorbeeld van het rode blokje eerder). Complementaire kleuren zijn kleuren die tegenover elkaar liggen in het kleurenspectrum (of de kleurencirkel), zoals:

- rood ↔ groen

- blauw ↔ oranje

- geel ↔ paars

Wanneer een object wordt belicht met licht in een complementaire kleur, zal het object dit licht grotendeels absorberen en daardoor donker lijken. De achtergrond (als die deze kleur wel reflecteert) blijft juist lichter. Als je bijv. voor oppervlaktestructuur of glans wilt inspecteren kun je juist **dezelfde kleur** als het object gebruiken om reflectie te maximaliseren, en zo zijn er meer overwegingen. De kleurencirkel is in fig.14 getoond.

<img src="../../images/lu1_reader/belichting_e050f45138aac82ec249e718f1852eceb375ea2e.png" width="306px" alt="figuur"/>  
Fig. 14: Kleurencirkel (https://fotografiebeginner.nl)

### Conclusie en meer informatie

Belichting is een cruciale factor in machine vision. Niet het object zelf wordt geanalyseerd, maar het beeld dat ontstaat door lichtinteractie.

Door de juiste belichting te kiezen kunnen:

- defecten zichtbaar worden

- metingen nauwkeuriger worden

- systemen betrouwbaarder functioneren

Een goed ontworpen belichting maakt vaak het verschil tussen een werkend en een falend vision-systeem.

Leveranciers van vision-systemen geven op hun websites vaak richtlijnen voor het kiezen van de belichting. Links naar verschillende websites zijn hieronder gegeven

[vision-doctor.com](https://www.vision-doctor.com/en/lighting/lighting-for-machine-vision.html?utm_source=chatgpt.com)

[FJW Optical](https://fjwoptical.com/blogs/blog/how-to-choose-the-right-machine-vision-lighting-for-industrial-imaging?utm_source=chatgpt.com)

[Edmund optics](https://www.edmundoptics.com/knowledge-center/application-notes/illumination/)

[keyence.com](https://www.keyence.com/products/vision/resources/vision-resources/basics-of-lighting-selection.jsp?utm_source=chatgpt.com)
