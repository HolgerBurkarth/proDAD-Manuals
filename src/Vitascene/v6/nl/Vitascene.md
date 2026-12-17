<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-17 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (nl). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/nl.json).
-->

<style>
  
  em 
  {
    background-color: gold;
    color: black;
    padding-left: 0.3em;
    padding-right: 0.3em;
    font-weight: bold;
  }
  h1
  {
    background-color: lightgray;

  }
  kbd
  {
    background-color: lightgray;
    color: black;
    border: 1px solid black;
    border-radius: 0.3em;
    border-color: black;
    padding-left: 0.3em;
    padding-right: 0.3em;
    margin-left: 0.2em;
    margin-right: 0.2em;

  }

</style>
# *p* <a name="Root"></a> proDAD Vitascene 6

![](./m/splash.png "Startscherm van proDAD Vitascene 6")

Vitascene is een verzameling licht- en beeldeffecten voor uw videobewerkingsprogramma. U past Vitascene toe als **filter** op een clip of als **overgang** tussen twee clips. Er zijn bijna 2.000 kant-en-klare presets: van filmlooks, onscherpte en lichtstralen tot effecten voor teksten en logo's en honderden overgangen.

De werkwijze is eenvoudig: preset kiezen, zo nodig aanpassen, klaar. Wie verder wil gaan, wijzigt de effecten met een paar schuifregelaars of animeert ze in de tijd met keyframes.

> Deze documentatie is geschreven door Holger Burkarth met behulp van AI.

> :bulb: In deze versie staan de namen in de interface van de videobewerkingsprogramma's in het Engels.


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> Inhoud

+ [*p.2* Nieuw in Vitascene 6](#new-features)
+ [*p.3* Systeemvereisten](#system-requirements)
+ [*p.4* Installatie en activering](#activation)
+ [*p.5* Hoofdinterface](#MainUI)
+ [*W* Workshops](#workshops)
+ [*A* Navigatie](#A)
+ [*B* Effect aanpassen](#B)
+ [*C* Voorbeeld](#C)
+ [*D* Tijdlijn en keyframes](#D)
+ [*E* Project en instellingen](#E)
+ [*F* Vitascene in het videobewerkingsprogramma](#F)
+ [*G* Help, info, updates](#G)
+ [*X.1* Sneltoetsen](#short-cuts)
+ [*X.2* Effectpakketten](#effect-packs)
+ [*X.3* Over proDAD, contact, copyright](#prodad)


<div style="page-break-after: always;"></div>

## *p.2* <a name="new-features"></a> Nieuw in Vitascene 6

Ten opzichte van Vitascene 5 is er vooral onder de motorkap veel veranderd:

- **Sneller dankzij de videokaart:** Vitascene rekent nu met Direct3D 11. Waar het videobewerkingsprogramma dat toestaat, wisselt Vitascene de beelden rechtstreeks op de videokaart uit (bijv. CUDA in Adobe Premiere Pro, OpenCL of CUDA in DaVinci Resolve). Voorbeeld en export worden daardoor duidelijk sneller.
- **Grotere kleurdiepte:** in Premiere Pro, DaVinci Resolve en VEGAS Pro verwerkt Vitascene beelden ook in 32-bits drijvende komma.
- **Nieuwe videobewerkingsprogramma's:** Vitascene werkt nu ook in Wondershare Filmora en in actuele versies van de bekende programma's (zie [*F* Vitascene in het videobewerkingsprogramma](#F)).
- **Vernieuwde interface:** donker, rustiger ontwerp, nieuwe pictogrammen en een zoekfunctie in de presets.

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.3* <a name="system-requirements"></a> Systeemvereisten

- Windows 10 of 11, 64-bits
- Videokaart met Direct3D 11
- Een van de ondersteunde videobewerkingsprogramma's (zie [*F*](#F))

Actuele gegevens vindt u op de productpagina: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Link auf die Produktseite von Vitascene 6 umstellen. -->


## *p.4* <a name="activation"></a> Installatie en activering

De setup installeert Vitascene en richt de plug-ins in voor alle gevonden videobewerkingsprogramma's. Start het programma daarna opnieuw, zodat het de Vitascene-effecten vindt.

- Proefversie: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Upgrade van een oudere versie: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)

Zonder licentie draait Vitascene in proefmodus: u kunt alle effecten uitproberen, maar het resultaat krijgt een watermerk. Om te ontgrendelen kiest u in het menu **Help** de optie **Activeer...** of **Licentiebestand laden ...** (zie [*G*](#G)).


<div style="page-break-after: always;"></div>

# *p.5* <a name="MainUI"></a> Hoofdinterface

Vitascene opent vanuit het videobewerkingsprogramma in een eigen venster. De zelfstandige versie heeft dezelfde interface.

![Hoofdvenster](./m/mainui.png "Hoofdvenster van Vitascene 6 met de gebieden A tot G")

+ [*A* Navigatie](#A): gebieden en pagina's van Vitascene kiezen
+ [*B* Effect aanpassen](#B): presets kiezen en schuifregelaars instellen
+ [*C* Voorbeeld](#C): het resultaat bekijken
+ [*D* Tijdlijn en keyframes](#D): afspelen, tijdstip kiezen, wijzigingen in de tijd
+ [*E* Project en instellingen](#E): menubalk en werkbalk
+ [*F* Vitascene in het videobewerkingsprogramma](#F): effect invoegen en terugkeren
+ [*G* Help, info, updates](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Workshops

+ [*W.1* Snel aan de slag](#workshop-quick-start)
+ [*W.2* Filter animeren met keyframes](#workshop-keyframes)
+ [*W.3* Overgang aanpassen](#workshop-transition)
+ [*W.4* Eigen preset opslaan](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* Snel aan de slag

Zo plaatst u een Vitascene-filter op een clip. Adobe Premiere Pro dient als voorbeeld; in andere programma's vindt u de items op de plek die in hoofdstuk [*F*](#F) staat.

> :exclamation: De workshops gebruiken het Vitascene-venster. Gebruik in DaVinci Resolve hiervoor het effect **Vitascene v6** (zie [*F.4*](#F.4)). In Wondershare Filmora kiest u de presets rechtstreeks in het programma en past u ze niet verder aan (zie [*F.6*](#F.6)).

> 1. Sleep het effect **Vitascene** uit de video-effecten (map **proDAD**) naar een clip in de tijdlijn.

> 2. Open Vitascene met de knop in de effectinstellingen van de clip.

> 3. Kies boven in de presetlijst een groep, bijv. **Film Look**. Een klik op een miniatuur toont het effect meteen in het [*C* Voorbeeld](#C).

![](./m/workshop-quickstart-2.png "Preset kiezen")

> :bulb: Met het zoekveld boven de presets vindt u effecten op naam, bijv. "Heart".

> 4. Pas het effect zo nodig aan, bijv. helderheid of sterkte (zie [*B* Effect aanpassen](#B)).

> 5. Keer terug met <kbd>F12</kbd> of met de knop **terug naar videobewerkingsprogramma**. Vitascene slaat de instellingen daarbij automatisch op in de clip.

![](./m/workshop-quickstart-3.png "Terug naar het videobewerkingsprogramma")

Om het effect later te wijzigen, opent u Vitascene opnieuw via de effectinstellingen van de clip.


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* Filter animeren met keyframes

Een effect hoeft niet over de hele lengte gelijk te blijven. Met keyframes laat u het bijvoorbeeld langzaam opkomen. Voorbeeld: lichtstralen (**Rays**) die achter een titel sterker worden.

> 1. Pas Vitascene toe op de clip en kies een preset uit de groep **Text/Logo + Rays** (zie [*W.1*](#workshop-quick-start)).

> 2. Schakel onder de tijdlijn **Keyframes** in.

![](./m/workshop-keyframes-1.png "Keyframes inschakelen")

> 3. Zet de tijdcursor aan het begin. Sleep de schuifregelaar voor de intensiteit van de stralen naar een lage waarde. Vitascene maakt daar automatisch een keyframe aan.

> 4. Zet de tijdcursor ongeveer in het midden en sleep dezelfde schuifregelaar naar een hoge waarde. Er ontstaat een tweede keyframe.

![](./m/workshop-keyframes-2.png "Twee keyframes in de tijdlijn")

> 5. Speel het effect af (<kbd>Spatie</kbd> of afspeelknop). De stralen worden tussen de twee keyframes geleidelijk sterker.

> 6. Keer met <kbd>F12</kbd> terug naar het videobewerkingsprogramma.

> :bulb: Een keyframe verwijdert u door de tijdcursor erop te zetten en op <kbd>Del</kbd> te drukken. Meer hierover in [*D.3*](#D.3).


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* Overgang aanpassen

> 1. Sleep **Vitascene** uit de overgangen van het programma tussen twee clips (zie [*F*](#F)).

> 2. Open Vitascene via de instellingen van de overgang.

> 3. Kies een groep in **Transition Group**, bijv. **Shape Wipes**, en klik op een preset.

![](./m/workshop-transition-1.png "Overgangspreset kiezen")

> 4. Speel de overgang af in het voorbeeld. In de tijdlijn ziet u hoe clip A overgaat in clip B.

> 5. Wijzig bijvoorbeeld de kleur van het licht of de zachtheid van de rand met de schuifregelaars (zie [*B*](#B)).

> 6. Keer met <kbd>F12</kbd> terug naar het videobewerkingsprogramma.

> :exclamation: De lengte van de overgang bepaalt het videobewerkingsprogramma. Wijzig die daar, niet in Vitascene.


## <a name="workshop-own-preset"></a> *W.4* Eigen preset opslaan

Hebt u een effect naar wens ingesteld, sla het dan op als eigen preset en gebruik het opnieuw in andere clips.

> 1. Stel het effect volledig in.

> 2. Sla het in de presetlijst op als nieuwe preset en geef het een naam.

> 3. In een andere clip vindt u de preset in dezelfde lijst en past u hem met één klik toe.


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Navigatie

![](./m/ui-a.png "Navigatie")

Links in het venster kiest u waaraan u werkt. De navigatie toont Vitascene naar keuze als:

- **Structuur:** de pagina's in de volgorde waarin u meestal werkt.
- **Indeling:** alle onderdelen van het huidige effect als boom.

U schakelt onderaan de navigatie om.

+ [*A.1* Gebieden](#A.1)
+ [*A.2* Terug en vooruit](#A.2)


## <a name="A.1"></a> *A.1* Gebieden

| Gebied | Waarvoor |
|---|---|
| **Filter-modellen** | Presets kiezen (bij een overgang de overgangspresets) |
| **Video A** / **Video B** | Bron van het effect; in het programma de video van de clip |
| **Filter** | De schuifregelaars van het eigenlijke effect, zie [*B*](#B) |
| **Kleurcorrectie** | Helderheid, contrast, verzadiging, tint, gamma |
| **Voorbeeld** | Een berekend voorbeeld maken, zie [*C.3*](#C.3) |
| **Exporteren** | Animatie of losse beelden uitvoeren, zie [*E.2*](#E.2) |
| **Instellingen** | Zie [*E.3*](#E.3) |
| **Recent geopende projecten** | Een eerder project openen |


## <a name="A.2"></a> *A.2* Terug en vooruit

Net als in een webbrowser springt u met **Terug** en **Volgende** tussen de laatst bezochte pagina's. Beide opdrachten staan in het menu **Extra's**.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Effect aanpassen

![](./m/ui-b.png "Presets en schuifregelaars")

Bovenaan ziet u de presets, daaronder de schuifregelaars van het gekozen effect. Elke preset is een volledig effect; de schuifregelaars wijzigen het.

+ [*B.1* Preset kiezen](#B.1)
+ [*B.2* Schuifregelaars bedienen](#B.2)
+ [*B.3* Bron: Video A en Video B](#B.3)
+ [*B.4* Kleurcorrectie](#B.4)
+ [*B.5* Effect onderbreken](#B.5)


## <a name="B.1"></a> *B.1* Preset kiezen

- Met de lijst bovenaan kiest u een groep, bijv. **Film Look** of **Sparkle**. Met de pijl ernaast gaat u naar de bovenliggende groep.
- Een klik op een miniatuur past de preset toe. De gekozen preset heeft een gekleurde rand.
- Het zoekveld vindt presets op naam.
- Met de knop rechtsboven kiest u de weergave van de lijst (grote of kleine pictogrammen, lijst).

> :bulb: Onder de presets staat een schuifregelaar **Specialisatie**. Die bundelt de belangrijkste regelaars van de gekozen preset, zonder dat u van pagina hoeft te wisselen.


## <a name="B.2"></a> *B.2* Schuifregelaars bedienen

![](./m/slider.png "Schuifregelaar met velden voor minimum, beginwaarde en maximum")

Naast de schuif heeft elke regelaar drie knoppen en een getalveld:

- **Schuif slepen:** waarde grof wijzigen.
- **Linker en rechter knop:** springt naar de kleinste of grootste gebruikelijke waarde.
- **Middelste knop (bijv. "0 %" of "neutraal"):** zet de regelaar terug op de beginwaarde.
- **Getalveld:** waarde exact invoeren; de kleine pijltjes ernaast wijzigen haar stapsgewijs.

Als **Keyframes** is ingeschakeld, maakt elke wijziging een keyframe op het huidige tijdstip (zie [*D.3*](#D.3)).


## <a name="B.3"></a> *B.3* Bron: Video A en Video B

In het videobewerkingsprogramma is **Video A** de clip waarop het filter staat. Bij een overgang is **Video A** de eerste en **Video B** de tweede clip. Normaal hoeft u hier niets in te stellen.

Onder **Vultype** kunt u in plaats van de video ook een effen kleur (**Effen kleur**) of een **Grafiek / Animatie** gebruiken, bijv. om een logo van een effect te voorzien.


## <a name="B.4"></a> *B.4* Kleurcorrectie

Met **Helderheid**, **Contrast**, **Verzadiging**, **Kleurnuance** en **Gamma** stemt u het resultaat af op uw video. De middelste knop **neutraal** zet elke waarde terug.


## <a name="B.5"></a> *B.5* Effect onderbreken

Houd de knop **Effect onderbreken** boven het voorbeeld ingedrukt om de video zonder effect te zien. Zo vergelijkt u snel voor en na.


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Voorbeeld

![](./m/ui-c.png "Voorbeeld")

Het voorbeeld toont het resultaat op het huidige tijdstip. Erboven staan de tijdpositie en de naam van de gekozen preset.

+ [*C.1* Weergavegrootte](#C.1)
+ [*C.2* Weergavekwaliteit](#C.2)
+ [*C.3* Berekend voorbeeld](#C.3)


## <a name="C.1"></a> *C.1* Weergavegrootte

Het veld met het percentage in de werkbalk (bijv. **50%**) bepaalt hoe groot het beeld wordt weergegeven. U kunt de grootte ook wijzigen met <kbd>+</kbd> en <kbd>-</kbd>.


## <a name="C.2"></a> *C.2* Weergavekwaliteit

In het menu **Weergave** kiest u tussen **gering - snel**, **midden**, **goed** en **hoogwaardig - eindresultaat**. Een lagere kwaliteit maakt het voorbeeld vloeiender; op het resultaat in het videobewerkingsprogramma heeft dat geen invloed.


## <a name="C.3"></a> *C.3* Berekend voorbeeld

Is een effect te zwaar om vloeiend af te spelen, bereken dan via **Voorbeeld** in de navigatie een voorbeeldanimatie. Die speelt daarna op volle snelheid af.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Tijdlijn en keyframes

![](./m/ui-d.png "Afspelen en tijdlijn")

+ [*D.1* Afspelen](#D.1)
+ [*D.2* Tijdlijn](#D.2)
+ [*D.3* Keyframes](#D.3)


## <a name="D.1"></a> *D.1* Afspelen

De middelste knop start en stopt het afspelen; de twee buitenste springen naar het begin of het einde. De regel eronder toont de huidige positie, de behaalde framerate en het afgespeelde bereik, bijv. "Play: 1,43 (46 fps) van 0,0 tot 2,0".


## <a name="D.2"></a> *D.2* Tijdlijn

De tijdlijn staat voor de lengte van het effect. De rode verticale lijn is de tijdcursor; sleep die om een tijdstip te kiezen. De twee markeringen aan de uiteinden begrenzen het afgespeelde bereik.

> :exclamation: In het videobewerkingsprogramma bepaalt de clip of de overgang de lengte. Die kunt u in Vitascene niet wijzigen.


## <a name="D.3"></a> *D.3* Keyframes

Met keyframes wijzigt u een effect in de tijd.

- **Inschakelen:** vinkje **Keyframes** onder de tijdlijn.
- **Plaatsen:** zet de tijdcursor op het gewenste tijdstip en wijzig dan een regelaar. Het keyframe verschijnt als ruit in de tijdlijn.
- **Wijzigen:** zet de tijdcursor op het keyframe en verstel de regelaar.
- **Verwijderen:** zet de tijdcursor op het keyframe en druk op <kbd>Del</kbd>.

Tussen twee keyframes berekent Vitascene de waarden zelf; het effect verandert dus gelijkmatig. Is **Keyframes** uitgeschakeld, dan geldt elke wijziging voor de hele lengte.

Workshop [*W.2*](#workshop-keyframes) toont een voorbeeld stap voor stap.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Project en instellingen

![](./m/ui-e.png "Menubalk en werkbalk")

+ [*E.1* Project](#E.1)
+ [*E.2* Exporteren](#E.2)
+ [*E.3* Instellingen](#E.3)
+ [*E.4* Ongedaan maken en opnieuw](#E.4)


## <a name="E.1"></a> *E.1* Project

In het videobewerkingsprogramma slaat Vitascene zijn instellingen op in de clip. Een eigen project hebt u alleen nodig als u een effect wilt bewaren of doorgeven. De opdrachten staan in het menu **Bestand** en in de werkbalk:

| Opdracht | Werking |
|---|---|
| **Nieuw project** | Beginnen met een leeg effect |
| **Openen ...** | Een opgeslagen Vitascene-project laden |
| **Opslaan** / **Opslaan als ...** | Het project opslaan |
| **Project toevoegen ...** | Een ander project achteraan toevoegen |
| **terug naar videobewerkingsprogramma** | Opslaan en terugkeren naar het programma (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* Exporteren

Onder **Exporteren** voert u het effect uit als **Animatie** (videobestand) of als **Afzonderlijke beelden** (beeldreeks). Dat is handig om een effect buiten het videobewerkingsprogramma te gebruiken, bijv. als achtergrond. Bij normaal gebruik als plug-in rendert het videobewerkingsprogramma; exporteren is dan niet nodig.


## <a name="E.3"></a> *E.3* Instellingen

### <a name="E.3.1"></a> *E.3.1* Zoekpaden voor afbeeldingen en animaties

Projecten bevatten de gebruikte afbeeldingen en animaties niet zelf, alleen hun pad. Opent u een project op een andere computer, dan zoekt Vitascene ontbrekende bestanden in de mappen die hier staan. Met **Nieuw** voegt u een map toe, met **Verwijderen** verwijdert u die.

> :exclamation: Submappen worden niet doorzocht.


## <a name="E.4"></a> *E.4* Ongedaan maken en opnieuw

<kbd>Ctrl</kbd>+<kbd>Z</kbd> maakt de laatste stap ongedaan; **Herstellen** in het menu **Bewerken** haalt hem terug.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Vitascene in het videobewerkingsprogramma

Vitascene werkt in alle videobewerkingsprogramma's op dezelfde manier:

1. Het Vitascene-**filter** op een clip plaatsen of de Vitascene-**overgang** tussen twee clips.
2. Vitascene openen via de effectinstellingen.
3. Preset kiezen en aanpassen.
4. Met <kbd>F12</kbd> terugkeren. De instellingen blijven in de clip opgeslagen.

De volgende paragrafen laten zien waar u de items vindt.

+ [*F.1* Adobe Premiere Pro](#F.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X en Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* Videokaart](#F.8)

> :bulb: Welke versies van de programma's worden ondersteund, staat in het overzicht [Plug-ins per videobewerkingsprogramma](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

De werkwijze is overal gelijk. Alleen de namen van vensters en menu's verschillen; die staan in de tabel van elk programma.

**Als filter**

![](./m/f-filter.png "Vitascene als filter")

1. In het effectenvenster van het programma de groep openen (**Locatie** in de tabel).
2. **Vitascene** op de clip slepen (**Invoegen**).
3. In de effectinstellingen het Vitascene-venster openen (**Openen**).

**Als overgang**

![](./m/f-transition.png "Vitascene als overgang")

1. In het effectenvenster de groep met overgangen openen.
2. **Vitascene** tussen twee clips slepen.
3. In de instellingen van de overgang het Vitascene-venster openen.

> :exclamation: Kies in DaVinci Resolve in stap 2 het effect **Vitascene v6** onder **Open FX** › **proDAD** (zie [*F.4*](#F.4)). In Wondershare Filmora vervalt stap 3; daar is elke preset een apart effect (zie [*F.6*](#F.6)).

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


## <a name="F.1"></a> *F.1* Adobe Premiere Pro

Productinformatie: [proDAD voor Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

| | Filter | Overgang |
|---|---|---|
| Locatie | **Effects** › **Video Effects** › **proDAD** | **Effects** › **Video Transitions** › **proDAD** |
| Invoegen | Op de clip slepen | Tussen twee clips slepen |
| Openen | **Effect Controls** › Vitascene › **Setup** | Overgang aanklikken › **Effect Controls** › **Custom** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

Productinformatie: [proDAD voor EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | Filter | Overgang |
|---|---|---|
| Locatie | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| Invoegen | Op de clip slepen | Tussen twee clips slepen |
| Openen | Dubbelklik op het item in het **Information palette** | Dubbelklik op het item in het **Information palette** |


Elke wijziging in Vitascene ziet u meteen ook in het voorbeeld van EDIUS.


## <a name="F.3"></a> *F.3* MAGIX Video Pro X en Video deluxe

Productinformatie: [proDAD voor MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | Filter | Overgang |
|---|---|---|
| Locatie | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| Invoegen | Clip selecteren, dan op **Vitascene** klikken | In de overgang van twee overlappende clips slepen |
| Openen | Start direct | Rechtsklik op de overgang › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

Productinformatie: [proDAD voor DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

In Resolve werkt u met het effect **Vitascene v6**. Via **Edit...** opent het het Vitascene-venster, waarin u de preset kiest en aanpast.

| | Filter | Overgang |
|---|---|---|
| Locatie | Pagina **Edit** › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | Pagina **Edit** › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| Invoegen | Op de clip slepen | Op de snede tussen twee clips slepen (clips eerst inkorten, zodat er materiaal voor de overgang is) |
| Openen | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | Overgang aanklikken › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

Tot u een preset kiest, toont Resolve een dambordpatroon. Terug naar Resolve gaat met <kbd>F12</kbd> of door het Vitascene-venster te sluiten en de vraag met **Yes** te beantwoorden.

> :bulb: **Vitascene Instant-FX:** met een tweede setup kunt u Vitascene daarnaast als verzameling kant-en-klare effecten installeren. Dan verschijnt elke preset als eigen item, verdeeld over 51 groepen zoals **Vitascene Film Look FX / Film Look**, met de toevoeging "-- Vitascene". Deze effecten past u toe zoals ze zijn; ze hebben geen knop **Edit...**.
>
> Zijn beide geïnstalleerd, dan vindt u het aanpasbare Vitascene altijd onder **Open FX** › **proDAD** › **Vitascene v6**. De groepen die met "Vitascene" beginnen, horen bij de Instant-FX. Productinformatie: [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

Productinformatie: [proDAD voor VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | Filter | Overgang |
|---|---|---|
| Locatie | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| Invoegen | Op de clip slepen | Tussen twee overlappende clips slepen |
| Preset kiezen | In het venster **Video Event FX** uit de lijst met presets | In het venster van de overgang uit de lijst met presets |


Er is één item per groep, bijv. **Vitascene Film Look**. De afzonderlijke presets van de groep kiest u in VEGAS als preset.


## <a name="F.6"></a> *F.6* Wondershare Filmora

Elke preset verschijnt als apart effect, gesorteerd op effectpakket en groep. Ook hier past u de presets toe zoals ze zijn; het Vitascene-venster opent niet.

| | Filter | Overgang |
|---|---|---|
| Locatie | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| Invoegen | Op de clip slepen | Tussen twee clips slepen |


> :exclamation: Voor snelle berekening op de videokaart moet in Filmora **Use GPU** ingeschakeld zijn.


## <a name="F.7"></a> *F.7* Pinnacle Studio

Productinformatie: [proDAD voor Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | Filter | Overgang |
|---|---|---|
| Locatie | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| Invoegen | Op de clip slepen | Naar het einde van een clip slepen |
| Openen | Dubbelklik op de magenta lijn in de clip › **Edit** | Rechtsklik op de overgang › **Transition effects** › **Edit** › **Edit** |


Bevestig na de terugkeer uit Vitascene het dialoogvenster van Studio met **OK**.


## <a name="F.8"></a> *F.8* Videokaart

Vitascene rekent altijd op de videokaart. Of de beelden daarnaast rechtstreeks op de videokaart met het programma worden uitgewisseld, hangt af van het programma en zijn instellingen:

| Videobewerkingsprogramma | Snelle weg |
|---|---|
| Adobe Premiere Pro | Renderer **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | GPU-verwerking **CUDA** of **OpenCL** |
| MAGIX | automatisch |
| Wondershare Filmora | **Use GPU** inschakelen |
| VEGAS Pro, EDIUS, Pinnacle Studio | Uitwisseling via het werkgeheugen |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Help, info, updates

In het menu **Help** vindt u:

| Opdracht | Werking |
|---|---|
| **Gebruiksaanwijzing ...** | Deze handleiding openen (<kbd>F1</kbd>) |
| **Over Vitascene ...** | Versie en licentie tonen |
| **Activeer...** / **Licentiebestand laden ...** | Vitascene ontgrendelen |
| **Service update ...** | Naar een nieuwere versie zoeken |
| **Bij problemen een e-mail sturen ...** | Een supportaanvraag voorbereiden |
| **Vitascene homepage openen ...** | Tips, FAQ en nieuws |

Op internet:

- Veelgestelde vragen: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Handleidingen en tutorials: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Contact met support: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* Sneltoetsen

| Toetsen | Werking | Zie ook |
|:---|:---|:---|
| <kbd>F12</kbd> | Opslaan en terugkeren naar het programma | [*F*](#F) |
| <kbd>F1</kbd> | Handleiding openen | [*G*](#G) |
| <kbd>Spatie</kbd> | Afspelen starten en stoppen | [*D.1*](#D.1) |
| <kbd>Del</kbd> | Keyframe bij de tijdcursor verwijderen | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | Voorbeeld vergroten / verkleinen | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Ongedaan maken | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | Project opslaan | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | Project openen | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | Afsluiten | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* Effectpakketten

Vitascene 6 bevat 1.972 presets: 294 filters en 1.678 overgangen in 20 effectpakketten.

### Filters

| Pakket | Presets | Inhoud |
|---|---:|---|
| Film Look FX | 63 | Bioscooplooks, extreme looks en oude film |
| Art Look FX | 43 | Getinte filmlooks, kunst- en contrastlooks |
| Defocus/Blur FX | 15 | Onscherpte en bokeh |
| Photo Frame FX | 36 | Fotolijsten, maskers en beeld-in-beeld |
| Lights/Reflections FX | 44 | Lichtstralen, fonkelingen, sterren, spotlicht |
| Text/Logo FX | 74 | Stralen, licht, schaduw, aura en afschuining voor teksten en logo's |
| View FX | 19 | Glas, vuil en tilt-shift |

### Overgangen

| Pakket | Presets | Inhoud |
|---|---:|---|
| Text | 48 | Overgangen met tekstwerking |
| Only IN/OUT | 172 | Effecten alleen voor in- of uitfaden |
| Defocus and Blur | 25 | Zachte overgangen met onscherpte en bokeh |
| Glitch | 316 | Digitale storingen |
| Seamless | 671 | Naadloze overgangen met beweging |
| Spectral | 153 | Kleurenspectra en lichtbreking |
| Ripples | 43 | Golven en cirkels |
| Lights and Reflections | 68 | Glitter, fonkelingen, licht en lichtstralen |
| Glow | 37 | Gloeiende veegovergangen |
| Fire and Ice | 33 | Doorbranden, vorst, regenboog |
| Misc | 31 | Vormen, radiaal en overig |
| Classics | 24 | Klassieke overgangen |
| Stripe | 57 | Strepen, bakstenen, echo, waaier, bladeren, sporen |


<div style="page-break-after: always;"></div>

## *X.3* <a name="prodad"></a> Over proDAD

Sinds 1990 ontwikkelt proDAD software voor video-effecten en videobewerking, waaronder Mercalli (stabilisatie), Heroglyph (titels) en Vitascene (licht- en beeldeffecten). De producten werken zelfstandig en als plug-in in veel videobewerkingsprogramma's.

![proDAD Logo](./m/prodad.png "proDAD Logo")

### <a name="contact"></a> Contact

- E-mail: [support@prodad.com](mailto:support@prodad.com)
- Telefoon: +49 (0)7462 9459 0
- Post: proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Duitsland
- Website: [www.proDAD.com](https://www.prodad.com)
- Contactformulier: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> Copyright

Copyright proDAD GmbH. Alle rechten voorbehouden.

Door te installeren gaat u akkoord met de licentieovereenkomst die de setup toont. Alle genoemde producten en merken zijn merken van hun respectieve eigenaars. Deze handleiding is met grote zorg opgesteld; fouten zijn echter niet volledig uit te sluiten. Technische en optische wijzigingen voorbehouden.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Duitsland * HRB 1077
