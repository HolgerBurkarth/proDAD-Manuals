<!-- title: Mercalli 7 Plug-ins -->
<!-- author: Holger Burkarth -->
<!-- version: 7.0 -->
<!-- date: 2026-12-30 -->

<!--
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Mercalli Enhanzr Fixr Denoisr Defishr Spherixr Remap Rolling Shutter CMOS Wobble OFX Resolve EDIUS VEGAS MAGIX NLE CUDA OpenCL
-->

<!--
ENTWURF. Offene Punkte sind mit "TODO" markiert (HTML-Kommentare, im PDF unsichtbar).
Bilder: synthetisch erzeugt mit ../tools (siehe ../image-list.md).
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

# *p* <a name="Root"></a> proDAD Mercalli 7

![](./m/splash.png "proDAD Mercalli 7")

Mercalli ist eine Sammlung von Plugins, die Videoaufnahmen direkt in Ihrem Schnittprogramm verbessern. Im Mittelpunkt steht **Mercalli Pro**, der eigentliche Stabilizer: Er analysiert die Bewegung der Kamera und gleicht Zittern, Stöße und ungleichmäßige Schwenks aus. Aufnahmen aus der Hand, aus dem Auto oder mit der Action-Cam wirken danach wie mit Stativ oder Schwebestativ gefilmt.

Dazu kommen vier Zusatz-Plugins:

- **CMOS Fixr** entfernt Wabbeln und Vibrationen.
- **Mercalli RT** stabilisiert in Echtzeit, ohne Analyse.
- **Picture Enhanzr RT** verbessert Kontrast, Helligkeit und Farbe.
- **Denoisr** verringert Bildrauschen.

Die Arbeitsweise ist einfach: Effekt auf den Clip ziehen, einstellen, fertig. Nur Mercalli Pro braucht vorher eine Analyse.

Homepage: [https://www.prodad.com](https://www.prodad.com)

<!-- TODO: Link auf die Produktseite von Mercalli 7 ergänzen, sobald es sie gibt. -->

---

**Softwareentwickler:** Holger Burkarth<br>
**Autor des Handbuchs:** Holger Burkarth. Diese Dokumentation wurde unter Einsatz von KI verfasst.<br>
**Holger Burkarth im Netz:** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> Inhaltsverzeichnis

+ [*p.2* Über proDAD](#prodad)
+ [*p.3* Kontakt & Rechtliche Hinweise](#contact)
+ [*p.4* Neu in Mercalli 7](#new-features)
+ [*p.5* Systemanforderungen](#system-requirements)
+ [*p.6* Installation](#installation)
+ [*p.7* Aktivierung und Lizenzen](#activation)
+ [*p.8* Welches Plugin wofür?](#plugins)
+ [*p.9* Das Fenster von Mercalli Pro](#MainUI)
+ [*W* Workshops](#workshops)
+ [*A* Mercalli Pro: Kamera](#A)
+ [*B* Mercalli Pro: Stabilisierung](#B)
+ [*C* Mercalli Pro: Ansicht](#C)
+ [*D* Mercalli Pro: Feinabstimmung](#D)
+ [*E* Zusatz-Plugins](#E)
  + [*E.1* CMOS Fixr](#E.1)
  + [*E.2* Mercalli RT](#E.2)
  + [*E.3* Picture Enhanzr RT](#E.3)
  + [*E.4* Denoisr](#E.4)
+ [*F* Die Plugins im Schnittprogramm](#F)
+ [*G* Hilfe, Info, Updates](#G)
+ [*X.1* Hinweise im Videobild](#messages)
+ [*X.2* Probleme und Lösungen](#troubleshooting)
+ [*X.3* Tastatur und Maus](#short-cuts)


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> Über proDAD

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD ist ein deutsches Unternehmen, das sich auf die Entwicklung und den Vertrieb hochwertiger Video- und Bildbearbeitungssoftware spezialisiert hat. Seit seiner Gründung im Jahr 1990 hat sich proDAD als Anbieter innovativer Lösungen für die Videobearbeitung etabliert.

proDAD verbindet Erfahrung in digitaler Bild- und Videotechnik mit eigener Softwareentwicklung. Die Produkte bieten Werkzeuge zum Optimieren, Bearbeiten und Gestalten von Videos und Bildern: Effekte, Filter, Stabilisierung und mehr. Sie zeichnen sich durch eine einfache Bedienung, hohe Leistung und hervorragende Qualität aus und eignen sich für Einsteiger wie für Profis.

Ein Schwerpunkt liegt auf der Videostabilisierung. proDAD hat mehrere patentierte Verfahren entwickelt, die Verwacklungen wirksam reduzieren und für ein ruhiges, professionelles Bild sorgen. Diese Technik setzen viele Profis bei Film, Fernsehen und Sportaufnahmen ein.

proDAD arbeitet eng mit führenden Herstellern von Schnittprogrammen zusammen. Die Produkte gibt es als eigenständige Programme, sie lassen sich aber auch nahtlos als Plugins in bestehende Schnittprogramme einbinden. Videoeditoren, Filmemacher, YouTuber und andere Kreative weltweit nutzen sie, um beeindruckende Videos zu gestalten.


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> Kontakt & Rechtliche Hinweise

### Kontaktinformationen

Wir bei proDAD beantworten gerne alle Fragen zu unserem Programm.

- **E-Mail:** [support@prodad.com](mailto:support@prodad.com)
- **Telefon:** +49 (0)7462 9459 0
- **Postanschrift:** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Deutschland
- **Homepage:** [www.proDAD.com](https://www.prodad.com)
- **Kontaktformular:** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> Lizenz- und Copyright-Informationen

**Mercalli** ist ein proprietäres Softwareprodukt, das von der proDAD GmbH entwickelt und vertrieben wird. Copyright © 2027 proDAD GmbH. Alle Rechte vorbehalten. Die Nutzung der Software unterliegt den Lizenzbedingungen der proDAD GmbH. Alle genannten Produkte und Marken sind Marken ihrer jeweiligen Eigentümer.

### Lizenzvereinbarung

- **Installation:** Mit der Installation der Software erklären Sie sich mit den Copyright-Bedingungen, der Lizenzvereinbarung und dem Lizenzierungsverfahren einverstanden.
- **Nutzung:** Die proDAD GmbH gewährt Ihnen das Recht, dieses Produkt für den vorgesehenen Zweck auf einem Computer zu nutzen.
- **Haftung:** Der Haftungsumfang für jegliche Ansprüche ist auf den Ersatz oder den Kaufpreis des Produkts beschränkt. Die proDAD GmbH und ihre Lizenznehmer haften nicht für Schäden, die aus der Unmöglichkeit der Nutzung dieses Produkts entstehen.
- **Dokumentation:** Die Anleitung wurde mit größter Sorgfalt erstellt; proDAD übernimmt jedoch keine Verantwortung für die Folgen unrichtiger Angaben oder Informationen. Technische und optische Änderungen vorbehalten.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Deutschland * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Neu in Mercalli 7

- **Neue Fenster:** dunkle, ruhige Oberfläche für alle Plugins. Mercalli Pro ist klar gegliedert in Kamera, Stabilisierung, Ansicht und Feinabstimmung.
- **Analyse auf einen Blick:** In Mercalli Pro steht neben **Stabilisierung**, ob der Clip analysiert ist. Fehlt eine Analyse, ist die Schaltfläche **Analysieren** golden.
- **Aktueller Zoom sichtbar:** Unter dem Stabilisierungswert lesen Sie ab, wie stark Mercalli Pro in das Bild zoomt.
- **Verständlichere Bedienung:** **+** und **−** ändern nur noch die Stärke der Stabilisierung und nie den Randmodus. Tooltips erklären die Bedienelemente.
- **Kameraoptik zuverlässiger:** Nach einem Wechsel der Kameraoptik verlangt Mercalli Pro eine neue Analyse. Stellen Sie die alte Optik wieder ein, gilt die alte Analyse sofort wieder.
- **Direkter Weg in DaVinci Resolve:** Mercalli Pro verarbeitet die Bilder direkt auf der Grafikkarte (CUDA oder OpenCL).
- **Anleitung als PDF:** Sie öffnet sich über **?** im Fenster des Plugins.

<!-- TODO: Holger: Liste prüfen und ergänzen (Stand aus den Änderungen vom Dezember 2026). -->


## *p.5* <a name="system-requirements"></a> Systemanforderungen

- Windows 10 oder 11, 64 Bit
- Grafikkarte mit aktuellem Treiber; CMOS Fixr braucht sie für die genauen Methoden
- Eines der unterstützten Schnittprogramme (siehe [*F*](#F))

> :bulb: Ob die Wiedergabe in Echtzeit läuft, hängt von der Auflösung, dem Codec, der Zeitleiste und Ihrem Computer ab.

<!-- TODO: Holger: Mindestwerte bestätigen (Windows-Version, DirectX 11, RAM, Grafikspeicher). -->


## *p.6* <a name="installation"></a> Installation

> 1. Schließen Sie alle Schnittprogramme.

> 2. Starten Sie das Setup mit einem Doppelklick und folgen Sie den Anweisungen.

> 3. Achten Sie darauf, dass in der Liste der Plugins Ihre Schnittprogramme markiert sind.

> 4. Starten Sie das Schnittprogramm. Die Mercalli-Plugins finden Sie im Ordner **proDAD** (siehe [*F*](#F)).

- Demoversion: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Upgrade von einer älteren Version: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


<div style="page-break-after: always;"></div>

## *p.7* <a name="activation"></a> Aktivierung und Lizenzen

### <a name="activation-steps"></a> Mercalli aktivieren

Nach dem Kauf erhalten Sie einen Aktivierungscode (Seriennummer), bei elektronischer Lieferung per E-Mail. So schalten Sie Mercalli frei:

> 1. Wenden Sie ein Mercalli-Plugin auf einen Clip an. Beim ersten Start fragt es nach dem Aktivierungscode.

> 2. Später öffnen Sie die Eingabe über die grüne Menüschaltfläche neben dem Schriftzug des Plugins, Punkt **Freischalten**.

> 3. Geben Sie den Aktivierungscode ein und klicken Sie auf **Aktivieren**.

> :exclamation: Für die Aktivierung braucht der Computer eine Internetverbindung. Schlägt sie fehl, prüfen Sie den Code und die Sicherheitseinstellungen (z. B. Firewall). Leicht zu verwechseln sind „1“ und „I“, „8“ und „B“ sowie „0“ und „O“.

<!-- TODO: Ablauf und Beschriftungen des Aktivierungsdialogs von 7.0 prüfen. -->

### <a name="account"></a> Kundenkonto auf prodad.com

Legen Sie auf [www.prodad.com](https://www.prodad.com) ein Kundenkonto an, mit derselben E-Mail-Adresse wie beim Kauf. Unter **Mein Konto** › **Meine Käufe** finden Sie Ihre Produkte mit den Aktivierungscodes. Mit **Aktivierung zurücksetzen** wird ein Code wieder frei, etwa für einen neuen Computer.

- Konto anlegen und bestätigen: [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- Aktivierung selbst zurücksetzen: [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- Code verloren: [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

### <a name="demo-mode"></a> Demoversion erkennen

Ohne Aktivierung laufen die Plugins als Demoversion. Sie können alles ausprobieren, im Bild steht aber das Produktlogo. Der Schalter **Logo** ist dann gesperrt. Nach der Aktivierung schalten Sie das Logo ab.


<div style="page-break-after: always;"></div>

## *p.8* <a name="plugins"></a> Welches Plugin wofür?

**Mercalli** ist der Name der ganzen Sammlung. Im Schnittprogramm wählen Sie das einzelne Plugin:

| Plugin | Aufgabe | Analyse nötig? | Kapitel |
|---|---|---|---|
| **Mercalli Pro** | Der Stabilizer: beruhigt verwackelte Videos bestmöglich | ja | [*A*](#A) bis [*D*](#D) |

**Zusatz-Plugins**

| Plugin | Aufgabe | Analyse nötig? | Kapitel |
|---|---|---|---|
| **CMOS Fixr** | Entfernt Wabbeln und Vibrationen eines CMOS-Sensors | nein | [*E.1*](#E.1) |
| **Mercalli RT** | Stabilisiert in Echtzeit, während Sie weiterarbeiten | nein | [*E.2*](#E.2) |
| **Picture Enhanzr RT** | Verbessert Kontrast, Helligkeit und Farbe | nein | [*E.3*](#E.3) |
| **Denoisr** | Verringert Bildrauschen, etwa in dunklen Aufnahmen | nein | [*E.4*](#E.4) |

Für besonders schwierige Aufnahmen kombinieren Sie CMOS Fixr und Mercalli Pro, siehe [*W.4*](#workshop-combine).

> :bulb: Manche Schnittprogramme zeigen **CMOS Fixr** als **CMOS Fixr Pro**. Nicht jedes Schnittprogramm bietet alle Plugins an.

<!-- TODO: Effektnamen von 7.0 in den Schnittprogrammen bestätigen. Belegt sind die Fenstertitel von 7.0 (Mercalli Pro, Mercalli RT, CMOS Fixr Pro, Picture Enhanzr RT, Denoisr) und die Effektlisten von v6. AutoColor ist der interne Name von Picture Enhanzr RT. -->


<div style="page-break-after: always;"></div>

# *p.9* <a name="MainUI"></a> Das Fenster von Mercalli Pro

![Mercalli Pro](./m/mainui.png "Mercalli Pro mit den Bereichen A bis D und dem Menü G")

+ [*A* Kamera](#A): Methode und Kameraoptik wählen
+ [*B* Stabilisierung](#B): analysieren und die Stärke einstellen
+ [*C* Ansicht](#C): Ergebnis, Vergleich und Diagramme
+ [*D* Feinabstimmung](#D): Bewegung, Rand, Perspektive und Bild
+ [*G* Hilfe, Info, Updates](#G): die grüne Menüschaltfläche

<div style="page-break-after: always;"></div>

**Kleines und großes Fenster**

![](./m/compact.png "Mercalli Pro in der kleinen Ansicht")

Für die meisten Clips reicht die kleine Ansicht mit Kamera und Stabilisierung. Der Schalter **Vergrößern** blendet Ansicht und Feinabstimmung ein.

**Schaltflächen unten**

| Schaltfläche | Wirkung |
|---|---|
| **Zurücksetzen** | Alle Einstellungen auf die Vorgaben von proDAD stellen |
| **Änderungen verwerfen** | Zurück zu dem Stand, der beim Öffnen des Fensters galt |
| **OK** | Einstellungen übernehmen und schließen |
| **Abbrechen** | Schließen, ohne die Änderungen zu übernehmen |

> :bulb: Manche Schnittprogramme zeigen das Fenster mit **Schließen** statt **OK** und **Abbrechen**. Andere zeigen dieselben Einstellungen direkt in ihren Effekteinstellungen. Die Bezeichnungen sind dort sehr ähnlich, siehe [*F*](#F).

<!-- TODO: Prüfen, in welchen Hosts "Schließen" erscheint und ob "Abbrechen" überall alle Änderungen zurücknimmt (belegt nur für MAGIX und Corel). -->


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Workshops

+ [*W.1* Schnellstart](#workshop-quick-start)
+ [*W.2* Ruhiger oder weniger Zoom?](#workshop-balance)
+ [*W.3* Action-Cam: die richtige Kameraoptik](#workshop-optics)
+ [*W.4* CMOS Fixr und Mercalli Pro kombinieren](#workshop-combine)


## <a name="workshop-quick-start"></a> *W.1* Schnellstart

So beruhigen Sie einen verwackelten Clip. Wo Sie den Effekt in Ihrem Schnittprogramm finden, steht in Kapitel [*F*](#F).

![](./m/host-filter.png "Mercalli Pro auf einen Clip ziehen")

> 1. Öffnen Sie in den Effekten Ihres Schnittprogramms den Ordner **proDAD**.

> 2. Ziehen Sie **Mercalli Pro** auf den Clip. Im Videobild erscheint der Hinweis **Videoanalyse erforderlich**.

> 3. Klicken Sie in den Effekteinstellungen auf **Analysieren**. Danach ist der Clip stabilisiert.

> 4. Spielen Sie den Clip ab. Gefällt Ihnen das Ergebnis, sind Sie fertig.

> :bulb: Schneiden Sie den Clip vor der Analyse auf die gewünschte Länge. Ändern Sie Anfang oder Ende später, ist eine neue Analyse nötig.


<div style="page-break-after: always;"></div>

## <a name="workshop-balance"></a> *W.2* Ruhiger oder weniger Zoom?

Mercalli Pro verschiebt und dreht jedes Bild, um die Bewegung auszugleichen. Damit dabei keine Ränder sichtbar werden, zoomt es etwas in das Bild. Je ruhiger das Video sein soll, desto stärker ist der Zoom.

![](./m/workshop-steps.png "Stabilisierung einstellen")

> 1. Wählen Sie unter **Kamera** die Methode. **Turbo** ist für die meisten Clips richtig.

> 2. Klicken Sie auf **Analysieren**.

> 3. Geht am Bildrand zu viel verloren, klicken Sie auf **−** (**weniger Zoom**). Wackelt es noch, klicken Sie auf **+** (**stabiler**). Unter dem Wert sehen Sie den aktuellen Zoom.

> 4. Bestätigen Sie mit **OK**.

> :bulb: Wählen Sie unter **Ansicht** den Eintrag **Horizontal vergleichen**. So sehen Sie Original und Ergebnis gleichzeitig (siehe [*C.1*](#C.1)).


<div style="page-break-after: always;"></div>

## <a name="workshop-optics"></a> *W.3* Action-Cam: die richtige Kameraoptik

Action-Cams filmen mit starkem Weitwinkel. Gerade Linien erscheinen am Rand gebogen (Fischauge). Kennt Mercalli Pro die Optik, rechnet es genauer.

> 1. Klicken Sie unter **Verwendete Kameraoptik** auf die Schaltfläche **Ohne Fischauge**.

> 2. Wählen Sie Ihre Kamera und den Bildwinkel, mit dem Sie gefilmt haben, z. B. „narrow“ für einen schmalen Bildwinkel.

> 3. Im Videobild erscheint **Videoanalyse erforderlich** mit dem Grund **Kameraoptik geändert**. Klicken Sie auf **Analysieren**.

![](./m/overlay.png "Hinweis im Videobild")

> :bulb: Steht Ihre Kamera nicht in der Liste, bleiben Sie bei **Ohne Fischauge**.


<div style="page-break-after: always;"></div>

## <a name="workshop-combine"></a> *W.4* CMOS Fixr und Mercalli Pro kombinieren

Bei Vibrationen, etwa an einem Motorrad oder einer Drohne, wabbelt das Bild in sich. Eine Stabilisierung allein behebt das nicht. Entfernen Sie zuerst das Wabbeln, dann stabilisieren Sie.

> 1. Wenden Sie **CMOS Fixr** auf den Clip an und wählen Sie die Vorlage **Präzise** (siehe [*E.1*](#E.1)).

> 2. Wenden Sie danach **Mercalli Pro** auf denselben Clip an.

> 3. Prüfen Sie die Reihenfolge in den Effekteinstellungen: **CMOS Fixr** muss vor **Mercalli Pro** stehen.

> 4. Klicken Sie in Mercalli Pro auf **Analysieren**.

> :exclamation: In Adobe Premiere Pro wenden Sie zuerst **CMOS Fixr** auf den Clip an, verschachteln den Clip dann in eine Sequenz und legen **Mercalli Pro** auf diese Sequenz.

<!-- TODO: Prüfen, ob die Verschachtelung in Premiere mit 7.0 noch nötig ist (Angabe aus der v6-Anleitung). -->


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Mercalli Pro: Kamera

![](./m/ui-a.png "Kamera")

Hier legen Sie fest, wie Mercalli Pro die Bewegung der Kamera berechnet.

+ [*A.1* Methode](#A.1)
+ [*A.2* Verwendete Kameraoptik](#A.2)
+ [*A.3* Rolling-Shutter-Kompensation](#A.3)
+ [*A.4* Kamera-Dynamik erhalten](#A.4)


## <a name="A.1"></a> *A.1* Methode

| Methode | Wofür |
|---|---|
| **Turbo** | Schnell und robust, gut bis sehr gut bei den meisten Aufnahmen. Das ist die Voreinstellung. |
| **AI** | Mit künstlicher Intelligenz, oft besser bei schwierigen Szenen |
| **AI+3D** | Wie **AI**, berücksichtigt zusätzlich das Kippen der Kamera und verringert perspektivische Verzerrungen |

> :exclamation: Nach einem Wechsel der Methode ist eine neue Analyse nötig.


## <a name="A.2"></a> *A.2* Verwendete Kameraoptik

Voreingestellt ist **Ohne Fischauge**. Haben Sie mit einer Action-Cam oder einem starken Weitwinkel gefilmt, wählen Sie hier Kamera und Bildwinkel (siehe [*W.3*](#workshop-optics)).

Nach einem Wechsel analysieren Sie den Clip neu. Stellen Sie die vorige Optik wieder ein, gilt die alte Analyse sofort wieder.


<div style="page-break-after: always;"></div>

## <a name="A.3"></a> *A.3* Rolling-Shutter-Kompensation

Fast alle heutigen Kameras haben einen CMOS-Sensor. Er liest das Bild Zeile für Zeile aus. Bewegt sich die Kamera dabei, wird das Bild schief oder gestaucht (Rolling-Shutter-Effekt). Im verwackelten Video fällt das kaum auf, nach der Stabilisierung aber schon.

Die Option gleicht diesen Fehler aus und ist voreingestellt. Schalten Sie sie nur ab, wenn Ihre Kamera keinen CMOS-Sensor hat.

> :bulb: Gegen starkes Wabbeln und Vibrationen hilft das Plugin [**CMOS Fixr**](#E.1).


## <a name="A.4"></a> *A.4* Kamera-Dynamik erhalten

Eingeschaltet bleiben gewollte Kamerabewegungen lebendig, etwa beim Mitgehen oder in Sportaufnahmen. Soll eine Aufnahme aus der Hand wie vom Stativ wirken, schalten Sie die Option aus.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Mercalli Pro: Stabilisierung

![](./m/ui-b.png "Stabilisierung")

+ [*B.1* Analysieren](#B.1)
+ [*B.2* Stabiler oder weniger Zoom](#B.2)


## <a name="B.1"></a> *B.1* Analysieren

![](./m/analysis-required.png "Analyse ist erforderlich")

Mercalli Pro untersucht den Clip einmal Bild für Bild. Oben rechts im Bereich steht der Zustand:

- **Analyse ist erforderlich:** Die Schaltfläche **Analysieren** ist golden. Klicken Sie darauf.
- **Analysiert:** Der Clip ist stabilisiert. Mit **Neu analysieren** wiederholen Sie die Analyse.

Eine neue Analyse ist nötig, wenn Sie den Clip austauschen, Anfang oder Ende ändern oder Methode und Kameraoptik wechseln. Der Grund steht als Hinweis im Videobild (siehe [*X.1*](#messages)). Alle anderen Einstellungen wirken sofort.

<!-- TODO: Automatische Analyse beschreiben (Einstellung und Verhalten je Schnittprogramm, belegt für Premiere). -->


## <a name="B.2"></a> *B.2* Stabiler oder weniger Zoom

| Element | Wirkung |
|---|---|
| **+** (**stabiler**) | Ruhigeres Bild, dafür mehr Zoom. Bei 100 % ist das Ende erreicht. |
| **−** (**weniger Zoom**) | Mehr vom Originalbild, dafür etwas unruhiger |
| Prozentwert | Stärke der Stabilisierung |
| Zeile darunter | Der gewählte Randmodus, z. B. **Ohne Rand** (siehe [*D.2*](#D.2)) |
| **Aktueller Zoom** | Zoom an der aktuellen Stelle, in Klammern der Bereich im ganzen Clip |
| Pfeil neben **Neu analysieren** | Eigene Änderungen verwerfen und die gewählte Methode mit ihren Vorgaben verwenden |

<!-- TODO: Reichweite des Rücksetz-Pfeils und Bedeutung der Zahlen in Klammern im Code prüfen. -->


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Mercalli Pro: Ansicht

![](./m/ui-c.png "Ansicht")

Diese Einstellungen bestimmen, was die Vorschau Ihres Schnittprogramms zeigt.

+ [*C.1* Ergebnis und Vergleich](#C.1)
+ [*C.2* Logo](#C.2)
+ [*C.3* Diagramme](#C.3)
+ [*C.4* Remap-Modus](#C.4)


## <a name="C.1"></a> *C.1* Ergebnis und Vergleich

![](./m/compare.png "Vergleich von Original und Ergebnis")

| Eintrag | Vorschau zeigt |
|---|---|
| **Ergebnis anzeigen** | das stabilisierte Video |
| **Horizontal vergleichen** | Original und Ergebnis nebeneinander |
| **Vertikal vergleichen** | Original und Ergebnis übereinander |
| **Original anzeigen** | das unveränderte Video |

> :exclamation: Stellen Sie vor dem Export wieder **Ergebnis anzeigen** ein. Der Vergleich erscheint sonst auch im fertigen Video.

<!-- TODO: Prüfen, ob "horizontal" nebeneinander bedeutet und ob der Vergleich in allen Hosts mit exportiert wird. -->


<div style="page-break-after: always;"></div>

## <a name="C.2"></a> *C.2* Logo

Blendet das Produktlogo im Video ein, zum Beispiel für ein Vergleichsvideo. In der Demoversion ist das Logo immer sichtbar und der Schalter gesperrt.


## <a name="C.3"></a> *C.3* Diagramme

![](./m/chart-menu.png "Auswahl der Diagramme")

Ein Diagramm in der Vorschau zeigt die Bewegung über die Länge des Clips. So erkennen Sie, wo das Video unruhig ist und wie stark Mercalli Pro eingreift.

| Diagramm | Zeigt | Zugehöriger Regler |
|---|---|---|
| **Schwenk** | Verschiebung waagerecht und senkrecht | **Kameraschwenk glätten** ([*D.1*](#D.1)) |
| **Rollen** | Drehung des Bildes | **Rollen - Ausgleichen** ([*D.1*](#D.1)) |
| **Zoom** | Zoombewegung der Kamera | **Zoom - Ausgleichen** ([*D.3*](#D.3)) |
| **CMOS-Sensor** | Korrektur der CMOS-Fehler (grün) und den Rest, der sich nicht korrigieren lässt (orange) | **Rolling-Shutter-Kompensation** ([*A.3*](#A.3)) |
| **X/Y-Achsen** | Kippen um die X-Achse (cyan) und die Y-Achse (magenta) | **X-Achse** und **Y-Achse - Ausgleichen** ([*D.3*](#D.3)) |
| **Dynamische Skalierung** | den verwendeten Zoom an jeder Stelle | **Dynamische Skalierung** ([*D.2*](#D.2)) |

**Zoom-Timeline-Ansicht** vergrößert den Ausschnitt um die aktuelle Stelle. Ein weiterer Eintrag zeigt das Diagramm besonders hoch an.

<!-- TODO: Deutschen Namen von "Extra High View" ergänzen, auch im Bild; Wirkung von "Zoom-Timeline-Ansicht" und die Farben mit 7.0 prüfen. -->


<div style="page-break-after: always;"></div>

## <a name="C.4"></a> *C.4* Remap-Modus

Der Remap-Modus bestimmt, wie genau die Bildpunkte berechnet werden:

| Modus | Qualität | Tempo |
|---|---|---|
| **Kubisch** (Beste) | am schärfsten, Voreinstellung | am langsamsten |
| **Linear** | guter Mittelweg | schneller |
| **Nächster** | einfachste Berechnung | am schnellsten |

Darunter steht, ob die Berechnung auf der Grafikkarte (GPU) läuft.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Mercalli Pro: Feinabstimmung

Die Reiter rechts brauchen Sie nur, wenn **+** und **−** nicht genügen. Jede Änderung sehen Sie sofort in der Vorschau.

+ [*D.1* Bewegung](#D.1)
+ [*D.2* Rand](#D.2)
+ [*D.3* Perspektive](#D.3)
+ [*D.4* Bild](#D.4)
+ [*D.5* Info](#D.5)


## <a name="D.1"></a> *D.1* Bewegung

![](./m/tab-movement.png "Reiter Bewegung")

- **Kameraschwenk glätten:** gleicht die Bewegung nach links, rechts, oben und unten aus. Dieser Regler hat die größte Wirkung. Weiter rechts wird das Video ruhiger.
- **Rollen - Ausgleichen:** gleicht das seitliche Kippen des Bildes aus. Schalten Sie es ab, wenn nur Schwenks beruhigt werden sollen.


<div style="page-break-after: always;"></div>

## <a name="D.2"></a> *D.2* Rand

![](./m/tab-border.png "Reiter Rand")

Gleicht Mercalli Pro eine Bewegung aus, verschiebt sich das Bild und am Rand entsteht eine Lücke. Der **Randmodus** legt fest, was damit geschieht:

| Randmodus | Wirkung |
|---|---|
| **Ohne Rand** | Mercalli Pro zoomt so weit, dass kein Rand zu sehen ist. Das ist die Voreinstellung. |
| **Beste Stabilisierung** | Weniger Zoom und das ruhigste Bild, dafür können Ränder sichtbar werden |
| **Forensische Ansicht** | Verkleinerte Ansicht ohne Begrenzung, um die Korrektur zu beurteilen |

![](./m/border-modes.png "Randmodi im Vergleich")

- **Mit Kantenfarben auffüllen:** füllt sichtbare Ränder mit den Farben der Bildkante statt mit Schwarz. Stört die Füllung, schalten Sie sie ab.
- **Zoom gegen Ränder:** wie weit Mercalli Pro zoomt, um Ränder zu verbergen. Bei sehr starkem Zoom wird das Bild unschärfer.
- **Dynamische Skalierung:** Bei 0 % ist der Zoom im ganzen Clip fast gleich. Höhere Werte lassen ihn schneller wechseln, sodass ruhige Stellen weniger Zoom brauchen.


<div style="page-break-after: always;"></div>

## <a name="D.3"></a> *D.3* Perspektive

![](./m/tab-perspective.png "Reiter Perspektive")

Diese Regler sind zunächst ausgeschaltet. Schalten Sie sie bei Bedarf einzeln ein:

- **X-Achse - Ausgleichen:** gleicht das Neigen der Kamera nach oben und unten aus.
- **Y-Achse - Ausgleichen:** gleicht das Drehen der Kamera nach links und rechts aus.
- **Zoom - Ausgleichen:** glättet ruckelige Zoomfahrten.


## <a name="D.4"></a> *D.4* Bild

![](./m/tab-image.png "Reiter Bild")

- **Rotation:** dreht das ganze Bild, etwa um einen schiefen Horizont gerade zu stellen.
- **Bildgröße:** vergrößert oder verkleinert das Bild. Dieser Zoom kommt zum Zoom der Stabilisierung hinzu.


## <a name="D.5"></a> *D.5* Info

Zeigt Format, Bildrate und den verwendeten Bereich des Clips. Diese Angaben helfen auch dem Support.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Zusatz-Plugins

+ [*E.1* CMOS Fixr](#E.1)
+ [*E.2* Mercalli RT](#E.2)
+ [*E.3* Picture Enhanzr RT](#E.3)
+ [*E.4* Denoisr](#E.4)

**Ansicht**, **Logo** und **Remap-Modus** arbeiten wie in Mercalli Pro, siehe [*C*](#C).


## <a name="E.1"></a> *E.1* CMOS Fixr

![](./m/cmos-fixr.png "CMOS Fixr")

CMOS Fixr entfernt Wabbeln, Wellen und Vibrationen, die beim zeilenweisen Auslesen eines CMOS-Sensors entstehen. Er stabilisiert nicht; das übernimmt danach Mercalli Pro (siehe [*W.4*](#workshop-combine)).

| Einstellung | Wirkung |
|---|---|
| Vorlage **Präzise** | Genaue Korrektur auf der Grafikkarte, braucht mehr Zeit |
| Vorlage **Superschnell** | Schnellere Korrektur auf der Grafikkarte, mit höherer Latenz |
| **Methode** | **Wobble/Vibrationen (Präzise/GPU)**, **Wobble/Vibrationen (Schnell/GPU)** oder **Schnellreparatur** |
| **Schneller (Höhere Latenz)** | Beschleunigt die schnelle Methode |
| **Sensor-Geschwindigkeit** | Wie schnell der Sensor das Bild ausliest. **Schätzen** ermittelt einen passenden Wert. Ein falscher Wert korrigiert zu viel oder zu wenig. |

<div style="page-break-after: always;"></div>

**Rand vermeiden** füllt Lücken, die durch die Korrektur entstehen:

- **Inpaint:** Bildteile aus Nachbarbildern, beste Qualität, mehr Rechenzeit
- **Spiegeln:** den Randbereich spiegeln
- **Wiederholen:** mit der Farbe der Bildkante füllen
- **Aus:** Rand bleibt schwarz

<!-- TODO: Einträge der Liste "Rand vermeiden" mit 7.0 abgleichen (Stand: v6-Anleitung). -->


<div style="page-break-after: always;"></div>

## <a name="E.2"></a> *E.2* Mercalli RT

![](./m/mercalli-rt.png "Mercalli RT")

Mercalli RT stabilisiert während der Wiedergabe, ohne vorherige Analyse.

**Kamera**

| Kamera | Wirkung |
|---|---|
| **Sportliche Kamera** | Folgt schnellen Bewegungen und entfernt nur Ruckeln und Zittern |
| **Gleitende Kamera** | Folgt der Kamera weich |
| **Schwebestativ** | Folgt stark verzögert, nur die beabsichtigte Bewegung bleibt |
| **Sci Kamera** | Wie **Schwebestativ**, aber ohne Begrenzung und ohne Randfüllung |
| **Fixierte Kamera** | Steht fest wie auf einem Stativ. Läuft das Bild heraus, stellen Sie **Glättung** unter 100 %. |

<div style="page-break-after: always;"></div>

**Stabilisierung verbessern, durch ...** bietet fertige Kombinationen: mehr sichtbare Randfehler oder mehr Zoom für ein ruhigeres Bild. **Glättung** bestimmt die Stärke.

**Score** zeigt oben, wie stabil das Ergebnis ist und ob Ihr Computer die Einstellungen in Echtzeit schafft. Höhere Werte sind besser.

<!-- TODO: Bedeutung des Score-Wertebereichs (z. B. -65) prüfen; vollständigen Text der ersten Option "Stabilisierung verbessern" ergänzen. -->

**Weitere Einstellungen**

| Einstellung | Wirkung |
|---|---|
| **Rand** | Wie Lücken am Rand gefüllt werden: **Inhalt bewusst füllen** holt passende Bildteile aus Nachbarbildern, **Spiegeln** und **Wiederholen** nutzen den Bildrand, **Schwarz** lässt die Lücke leer |
| **Skalierung** | Der Zoom, der mindestens verwendet wird. Mehr Zoom erlaubt mehr Stabilisierung. |
| **Rolling-Shutter Korrektur** | Gleicht CMOS-Verzerrungen aus. Bei **Schwebestativ** und **Fixierte Kamera** nicht wählbar, weil diese Kameras das Wabbeln immer verringern. |
| **Sensor-Geschwindigkeit** | Muss zur Kamera passen, meist 100 bis 200 %. Mercalli RT ermittelt den Wert selbst. |
| **Dynamische Skalierung** | Zoomt bei starkem Wackeln mehr, bei ruhigen Stellen weniger. **Latenzzeit** bestimmt, wie träge der Zoom wechselt, **Max. Skalierung** die Obergrenze. |
| **Maximal akzeptierter Bildrand** | Wie groß die Lücke am Rand werden darf |
| **Inhalt bewusst füllen** | Wie viele vorherige und zukünftige Bilder zum Füllen dienen. Höhere Werte brauchen mehr Rechenzeit. |

**Kontrolle in der Vorschau**

- **Kreuz:** Rote Balken zeigen, dass die Einstellungen eine nötige Korrektur begrenzen. Erhöhen Sie dann **Skalierung** oder **Maximal akzeptierter Bildrand**.
- **Grenzen:** zeigt die größte mögliche Verschiebung und den echten Bildrand.
- **Diagnose:** zeigt Diagramme zu Bewegung, Drehung, Zoom und Rechenzeit.


<div style="page-break-after: always;"></div>

## <a name="E.3"></a> *E.3* Picture Enhanzr RT

![](./m/picture-enhanzr.png "Picture Enhanzr RT")

Picture Enhanzr RT verbessert Kontrast und Helligkeit automatisch, passend zum jeweiligen Bild.

| Einstellung | Wirkung |
|---|---|
| Vorlage **Normal** | Ausgewogene Helligkeit und ausgewogener Kontrast |
| Vorlage **Intensiv** | Kräftigere Dynamik |
| **Dynamik** | Verstärkt den Kontrast |
| **Helligkeit** | Macht das Video heller oder dunkler |
| **Sättigung** | Verstärkt oder verringert die Farben |
| **Kacheln** | Teilt das Bild für die Berechnung auf, z. B. in 6 x 6 Felder. So werden helle und dunkle Bereiche getrennt verbessert. Zu viele Felder können das Bild übersteuern. |
| **Sichere Farben** | Begrenzt die Farben auf einen sicheren Bereich |

<!-- TODO: Genaue Wirkung von "Sichere Farben" prüfen (in der v6-Anleitung nicht beschrieben). -->


<div style="page-break-after: always;"></div>

## <a name="E.4"></a> *E.4* Denoisr

![](./m/denoisr.png "Denoisr")

Denoisr verringert Bildrauschen, etwa in Nachtaufnahmen, Innenräumen oder bei hoher ISO-Empfindlichkeit.

> 1. Wählen Sie eine der **Vorlagen** **I** bis **IV** als Ausgangspunkt.

> 2. Passen Sie bei Bedarf die Regler an, während der Clip läuft.

| Regler | Wirkung |
|---|---|
| **Luma-Bildrauschen (räumlich)** | Glättet Helligkeitsrauschen innerhalb eines Bildes, z. B. Körnung in Schatten |
| **Luma-Bewegungsrauschen (zeitlich)** | Mittelt Helligkeitsrauschen über mehrere Bilder und erhält so mehr Details |
| **Chroma-Bildrauschen (räumlich)** | Glättet Farbrauschen innerhalb eines Bildes, z. B. bunte Flecken |
| **Chroma-Bewegungsrauschen (zeitlich)** | Mittelt Farbrauschen über mehrere Bilder |

> :exclamation: Zu hohe räumliche Werte verwischen feine Details. Zu hohe zeitliche Werte können bei schnellen Bewegungen Nachzieheffekte erzeugen.

> :bulb: Die zeitlichen Regler beurteilen Sie nur bei laufender Wiedergabe richtig, nicht am Standbild.

<!-- TODO: Unterschiede der Vorlagen I bis IV ergänzen. -->


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Die Plugins im Schnittprogramm

Der Ablauf ist überall gleich: Effekt aus dem Ordner **proDAD** auf den Clip ziehen, Einstellungen öffnen, bei Mercalli Pro **Analysieren**. Die folgenden Tabellen zeigen, wo Sie die Einträge finden.

+ [*F.1* Adobe Premiere Pro und After Effects](#F.1)
+ [*F.2* DaVinci Resolve](#F.2)
+ [*F.3* VEGAS Pro](#F.3)
+ [*F.4* MAGIX Video Pro X und Video deluxe](#F.4)
+ [*F.5* Grass Valley EDIUS](#F.5)
+ [*F.6* Corel VideoStudio](#F.6)

> :bulb: Welche Plugins und Versionen Ihr Schnittprogramm unterstützt, steht auf der Übersicht [Plugins je Schnittprogramm](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

<!-- TODO: Menüpfade und Umfang je Host mit 7.0 prüfen. Sie stammen aus der v6-Anleitung und der Vitascene-6-Anleitung. -->


## <a name="F.1"></a> *F.1* Adobe Premiere Pro und After Effects

Produktinfos: [proDAD für Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

| Schritt | Premiere Pro | After Effects |
|---|---|---|
| Ort | **Effekte** › **Videoeffekte** › **proDAD** | **Effekte und Vorgaben** › **proDAD** |
| Einfügen | Auf den Clip ziehen | Auf die Ebene ziehen |
| Einstellen | Clip anklicken › **Effekteinstellungen** | Ebene anklicken › **Effekteinstellungen** |

Alle Einstellungen stehen direkt in den Effekteinstellungen, in denselben Gruppen wie im Fenster des Plugins.


## <a name="F.2"></a> *F.2* DaVinci Resolve

Produktinfos: [proDAD für DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

| Schritt | So geht es |
|---|---|
| Ort | Seite **Edit** › **Effects** › **Open FX** › **Filters** › **proDAD** |
| Einfügen | Auf den Clip ziehen |
| Einstellen | Clip anklicken › **Inspector** › **Effects** |

Weitere Einstellungen erscheinen, wenn Sie die erweiterten Einstellungen einblenden. Ist in Resolve **CUDA** oder **OpenCL** gewählt, bleiben die Bilder für Mercalli Pro auf der Grafikkarte.


<div style="page-break-after: always;"></div>

## <a name="F.3"></a> *F.3* VEGAS Pro

Produktinfos: [proDAD für VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| Schritt | So geht es |
|---|---|
| Ort | **Videoeffekte** › **Drittanbieter** |
| Einfügen | Auf den Clip ziehen |
| Einstellen | Das Effektsymbol im Clip anklicken |


## <a name="F.4"></a> *F.4* MAGIX Video Pro X und Video deluxe

Produktinfos: [proDAD für MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| Schritt | So geht es |
|---|---|
| Ort | **Effekte** › **Videofilter** › **proDAD** |
| Einfügen | Clip markieren, dann den Effekt anklicken |
| Einstellen | Die wichtigsten Regler stehen in den Effekteinstellungen, **Bearbeiten** öffnet das Fenster des Plugins |


<div style="page-break-after: always;"></div>

## <a name="F.5"></a> *F.5* Grass Valley EDIUS

Produktinfos: [proDAD für EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| Schritt | So geht es |
|---|---|
| Ort | **Effekt** › **Videofilter** › **proDAD** |
| Einfügen | Auf den Clip ziehen |
| Einstellen | Doppelklick auf den Eintrag in der **Informationspalette** |

> :exclamation: CMOS Fixr arbeitet in EDIUS mit einem Versatz von ein bis zwei Bildern zum Ton. Die Korrektur erscheint erst, wenn Sie drei bis vier Bilder in Folge vorwärts gehen oder den Clip abspielen.


## <a name="F.6"></a> *F.6* Corel VideoStudio

| Schritt | So geht es |
|---|---|
| Ort | **FX** › **proDAD** |
| Einfügen | Auf den Clip ziehen |
| Einstellen | Doppelklick auf den Clip › **Effekt** › **Filter anpassen** |

<!-- TODO: Holger: Erscheint Mercalli 7 für Corel VideoStudio? Wenn nicht, diesen Abschnitt streichen. -->


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Hilfe, Info, Updates

Die grüne Schaltfläche neben dem Schriftzug öffnet ein Menü mit Hilfe, Tutorials, Mitteilungen und Informationen:

| Befehl | Wirkung |
|---|---|
| **Freischalten** | Aktivierungscode eingeben (siehe [*p.7*](#activation)) |
| **Mitteilungen** | Neuigkeiten von proDAD. Die rote Zahl am Logo zeigt neue Mitteilungen. |
| **Tutorials** | Videos und Beispiele |
| **Hilfe** | Diese Anleitung öffnen, ebenso mit **?** in der Titelleiste |
| **Über** | Version und Lizenz anzeigen |

<!-- TODO: Menüeinträge mit 7.0 abgleichen, Bedeutung der roten Zahl bestätigen. -->

Im Internet:

- Häufige Fragen: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Anleitungen und Tutorials: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Support kontaktieren: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

> :exclamation: Schließen Sie vor einem Update alle Schnittprogramme.


<div style="page-break-after: always;"></div>

# <a name="messages"></a> *X.1* Hinweise im Videobild

Kann ein Plugin gerade nicht arbeiten, steht der Grund in der Vorschau. Der Hinweis erscheint auch im exportierten Video. Beheben Sie ihn also vor dem Export.

**Mercalli Pro: Videoanalyse erforderlich**

| Grund | Was ist passiert? |
|---|---|
| **Erste Verwendung** | Der Clip wurde noch nicht analysiert |
| **Kameraoptik geändert** | Eine andere Kameraoptik ist gewählt |
| Methode geändert | Eine andere Kamera-Methode ist gewählt |
| Clip ausgetauscht | Der Effekt liegt auf einem anderen Clip |
| Neuer Bereich oder neue Dauer | Anfang oder Ende des Clips wurde geändert |
| **Interlace/Progressiv geändert** | Das Halbbild-Verfahren wurde geändert |
| **Fade-Bereich geändert** | Eine Ein- oder Ausblenddauer wurde geändert |

In allen Fällen hilft ein Klick auf **Analysieren**.

**Andere Hinweise**

| Hinweis | Lösung |
|---|---|
| **Gemischte Bildraten werden nicht unterstützt** | Projekt und Clip auf dieselbe Bildrate stellen |
| **GPU nicht verfügbar** (CMOS Fixr) | Treiber der Grafikkarte aktualisieren oder als Methode **Schnellreparatur** wählen |
| **Unterschiedliche Bildraten** (CMOS Fixr) | Auf **Schätzen** klicken, damit die Sensor-Geschwindigkeit wieder passt |
| **Vorschau nicht anzeigbar** (CMOS Fixr) | In der Zeitleiste drei Bilder vorwärts gehen |

<!-- TODO: Hinweistexte mit 7.0 abgleichen (Stand: v6-Anleitung; nur "Kameraoptik geändert" ist für 7.0 belegt). -->


<div style="page-break-after: always;"></div>

# <a name="troubleshooting"></a> *X.2* Probleme und Lösungen

| Problem | Lösung |
|---|---|
| Das Logo lässt sich nicht abschalten | Das Plugin ist noch nicht aktiviert, siehe [*p.7*](#activation) |
| Die Aktivierung schlägt fehl | Internetverbindung, Firewall und Schreibweise des Codes prüfen |
| Das Bild ist zu stark gezoomt | Auf **−** klicken oder die [**Dynamische Skalierung**](#D.2) erhöhen |
| Am Rand erscheinen schwarze Flächen | Randmodus **Ohne Rand** wählen, siehe [*D.2*](#D.2) |
| Der Rand flimmert oder wirkt verschmiert | **Mit Kantenfarben auffüllen** ausschalten oder **Ohne Rand** wählen |
| Das Bild wabbelt nach der Stabilisierung | **Rolling-Shutter-Kompensation** einschalten; hilft das nicht, zuerst [CMOS Fixr](#workshop-combine) anwenden |
| Mercalli Pro beruhigt eine schwierige Szene nicht genug | Methode **AI** oder **AI+3D** wählen und neu analysieren |


# ⌨️ <a name="short-cuts"></a> *X.3* Tastatur und Maus

| Eingabe | Wirkung |
|:---|:---|
| <kbd>↑</kbd> ; <kbd>↓</kbd> im Zahlenfeld | Wert erhöhen / verringern |
| Mausrad über dem Zahlenfeld | Wert erhöhen / verringern |
| <kbd>Tab</kbd> | Zum nächsten Bedienelement springen |

<!-- TODO: Mausrad ist nur im Code gelesen, nicht ausprobiert. -->
