<!-- title: Mercalli 7 Plug-ins -->
<!-- author: Holger Burkarth -->
<!-- version: 7.0 -->
<!-- date: 2026-12-30 -->

<!--
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Mercalli Enhanzr Fixr Denoisr Defishr Spherixr Remap Rolling Shutter CMOS Wobble OFX Resolve EDIUS VEGAS MAGIX NLE CUDA OpenCL Wondershare Filmora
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

- **CMOS Fixr Pro** entfernt Wabbeln und Vibrationen.
- **Mercalli RT** stabilisiert sofort, ohne Analyse.
- **Picture Enhanzr** verbessert Kontrast, Helligkeit und Farbe.
- **Denoisr** verringert Bildrauschen.

Die Arbeitsweise ist einfach: Effekt auf den Clip ziehen, einstellen, fertig. Nur Mercalli Pro braucht eine Analyse, und in vielen Schnittprogrammen startet es sie von selbst (siehe [*B.3*](#auto-analysis)).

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
+ [*p.4* Das Mercalli-Paket im Überblick](#overview)
+ [*p.5* Neu in Mercalli 7](#new-features)
+ [*p.6* Systemanforderungen](#system-requirements)
+ [*p.7* Installation](#installation)
+ [*p.8* Aktivierung und Lizenzen](#activation)
+ [*p.9* Welches Plugin wofür?](#plugins)
+ [*p.10* Das Fenster von Mercalli Pro](#MainUI)
+ [*W* Workshops](#workshops)
+ [*A* Mercalli Pro: Kamera](#A)
+ [*B* Mercalli Pro: Stabilisierung](#B)
  + [*B.3* Automatische Analyse](#auto-analysis)
+ [*C* Mercalli Pro: Ansicht](#C)
+ [*D* Mercalli Pro: Feinabstimmung](#D)
  + [*D.6* Extreme Werte vermeiden](#extreme-values)
+ [*E* Zusatz-Plugins](#E)
  + [*E.1* CMOS Fixr Pro](#E.1)
  + [*E.2* Mercalli RT](#E.2)
  + [*E.3* Picture Enhanzr](#E.3)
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

**Mercalli** ist ein proprietäres Softwareprodukt, das von der proDAD GmbH entwickelt und vertrieben wird. Copyright © 2006–2027 proDAD GmbH. Alle Rechte vorbehalten. Die Nutzung der Software unterliegt den Lizenzbedingungen der proDAD GmbH. Alle genannten Produkte und Marken sind Marken ihrer jeweiligen Eigentümer.

### Lizenzvereinbarung

- **Installation:** Mit der Installation der Software erklären Sie sich mit den Copyright-Bedingungen, der Lizenzvereinbarung und dem Lizenzierungsverfahren einverstanden.
- **Nutzung:** Die proDAD GmbH gewährt Ihnen das Recht, dieses Produkt für den vorgesehenen Zweck auf einem Computer zu nutzen.
- **Haftung:** Der Haftungsumfang für jegliche Ansprüche ist auf den Ersatz oder den Kaufpreis des Produkts beschränkt. Die proDAD GmbH und ihre Lizenznehmer haften nicht für Schäden, die aus der Unmöglichkeit der Nutzung dieses Produkts entstehen.
- **Dokumentation:** Die Anleitung wurde mit größter Sorgfalt erstellt; proDAD übernimmt jedoch keine Verantwortung für die Folgen unrichtiger Angaben oder Informationen. Technische und optische Änderungen vorbehalten.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Deutschland * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="overview"></a> Das Mercalli-Paket im Überblick

**Verwackelt war gestern.** Ob aus der Hand, vom Motorrad oder von der Drohne gefilmt: Mercalli verwandelt unruhige Aufnahmen in Videos, die man gerne ansieht. Fünf Plugins, ein Paket, direkt in Ihrem Schnittprogramm.

### <a name="highlights"></a> Highlights

**[Mercalli Pro](#A): Bilder wie vom Schwebestativ**

- **Ein Klick, und das Bild wird ruhig:** Effekt auf den Clip ziehen, analysieren, staunen. Mit [**+** und **−**](#B.2) bestimmen Sie, wie ruhig es wird.
- **Künstliche Intelligenz für schwere Fälle:** [**AI** und **AI+3D**](#A.1) sind für die kniffligen Szenen da. Für alles andere ist **Turbo** schnell zur Stelle.
- **Kennt Ihre Kamera:** Fertige [Profile](#A.2) zähmen das Fischauge vieler Action-Cams, und den [Rolling-Shutter-Effekt](#A.3) gleicht Mercalli Pro gleich mit aus.
- **Ruhig, aber lebendig:** Zittern und Stöße gehen, [Ihre Kameraführung bleibt](#A.4). Und vom Bild geht [nur so viel verloren wie nötig](#D.2).
- **Einmal analysiert, frei geschnitten:** Kürzen Sie den Clip und ändern Sie die Stabilisierung, so oft Sie wollen. Das Ergebnis sehen Sie sofort.

**[Mercalli RT](#E.2): stabil ab dem ersten Bild**

- **Keine Analyse, keine Wartezeit:** abspielen und das ruhige Bild sofort sehen.
- **Fünf virtuelle Kameras:** Wählen Sie Ihren Look, von sportlich bis fest wie auf dem Stativ.
- **Ränder, die kaum auffallen:** Fehlende Bildteile holt Mercalli RT aus den Nachbarbildern.

**[CMOS Fixr Pro](#E.1): Schluss mit Wackelpudding**

- **Rettet scheinbar verlorene Aufnahmen:** Wabbeln, Wellen und Vibrationen verschwinden mit der Kraft Ihrer Grafikkarte.
- **Das Dreamteam:** Zusammen mit Mercalli Pro meistert es selbst [extreme Aufnahmen](#workshop-combine).

**[Picture Enhanzr](#E.3): mehr Brillanz auf Knopfdruck**

- **Holt heraus, was im Bild steckt:** Kontrast und Helligkeit passen sich automatisch jedem Bild an, in hellen wie in dunklen Bereichen.

**[Denoisr](#E.4): klare Bilder, auch bei Nacht**

- **Weniger Rauschen, mehr Details:** Denoisr nutzt mehrere Bilder zugleich und schont so feine Strukturen. Vier Vorlagen führen schnell zum Ziel.

**Überzeugen Sie sich selbst:** Vergleichen Sie [Original und Ergebnis](#C.1) direkt nebeneinander. Welches Plugin in welchem Schnittprogramm läuft, steht in [*p.9*](#plugins).


<div style="page-break-after: always;"></div>

## *p.5* <a name="new-features"></a> Neu in Mercalli 7

- **Automatische Analyse:** Fehlt einem Clip die Analyse, holt Mercalli Pro sie in Premiere Pro, After Effects, dem Media Encoder und MAGIX selbst nach. Ein Symbol im Infobereich der Taskleiste (Tray) zeigt den Fortschritt und legt fest, wann das geschieht, siehe [*B.3*](#auto-analysis).
- **Mehr Arbeit auf der Grafikkarte (GPU):** Mercalli Pro berechnet das stabilisierte Bild in Premiere Pro, DaVinci Resolve und MAGIX direkt auf der Grafikkarte. Das beschleunigt in Premiere Pro vor allem den Export in 4K, siehe [Grafikkarte nutzen](#gpu).
- **Mehr Farbtiefe bei Adobe:** After Effects jetzt auch mit 32 Bit (Float), 16 Bit in After Effects und Premiere Pro verbessert, siehe [Farbtiefe](#color-depth).
- **Neue Fenster:** dunkle, ruhige Oberfläche. Mercalli Pro ist klar gegliedert in Kamera, Stabilisierung, Ansicht und Feinabstimmung.
- **Analyse auf einen Blick:** In Mercalli Pro steht neben **Stabilisierung**, ob der Clip analysiert ist. Fehlt eine Analyse, ist die Schaltfläche **Analysieren** golden.
- **Aktueller Zoom sichtbar:** Unter dem Stabilisierungswert lesen Sie ab, wie stark Mercalli Pro in das Bild zoomt.
- **Verständlichere Bedienung:** **+** und **−** ändern nur noch die Stärke der Stabilisierung und nie den Randmodus. Tooltips erklären die Bedienelemente.
- **Kameraoptik zuverlässiger:** Nach einem Wechsel der Kameraoptik verlangt Mercalli Pro eine neue Analyse. Stellen Sie die alte Optik wieder ein, gilt die alte Analyse sofort wieder.
- **Anleitung als PDF:** Sie öffnet sich über **?** im Fenster des Plugins.

<!-- TODO: Holger: Liste prüfen und ergänzen (Stand aus den Änderungen vom Dezember 2026). -->


### <a name="gpu"></a> Grafikkarte nutzen

| Schnittprogramm | Mercalli Pro berechnet das Bild auf ... |
|---|---|
| Premiere Pro, Media Encoder | der **Grafikkarte** ab Version 2027 (27.0) mit NVIDIA-Karte, wenn als Renderer CUDA eingestellt ist. Der Prozessor rechnet Halbbilder, Sequenzen mit nicht quadratischen Pixeln, Clips ohne fertige Analyse und Clips, die kleiner als die Sequenz sind (z. B. 720p in HD). |
| MAGIX | der **Grafikkarte** (DirectX 11, alle Hersteller) bei Projekten mit ganzer Bildrate, zum Beispiel 25, 30, 50 oder 60 Bildern pro Sekunde. Bei 23,976, 29,97 und 59,94 rechnet der Prozessor. |
| OFX: DaVinci Resolve | der **Grafikkarte** (NVIDIA, über CUDA oder OpenCL). Mit anderen Grafikkarten rechnet der Prozessor. |
| Alle anderen | dem Prozessor: After Effects, VEGAS Pro, Wondershare Filmora, EDIUS, Corel VideoStudio |

Das Ergebnis ist praktisch gleich.

**CMOS Fixr Pro** nutzt für seine genauen Methoden überall die Grafikkarte, auch in Premiere Pro. **Mercalli RT**, **Picture Enhanzr** und **Denoisr** rechnen auf dem Prozessor.

<!-- TODO: Holger: GPU-Tabelle bestätigen (Stand Quelltext 2026-12-30; Resolve mit CUDA/Studio und 4K noch nicht geprüft; Premiere 2027 nur mit NVIDIA geprüft; H.264 mit nicht quadratischen Pixeln im Media Encoder nicht geprüft). -->


<div style="page-break-after: always;"></div>

## *p.6* <a name="system-requirements"></a> Systemanforderungen

- Windows 10 oder 11, 64 Bit
- Grafikkarte mit aktuellem Treiber; CMOS Fixr Pro braucht sie für die genauen Methoden
- Eines der unterstützten Schnittprogramme (siehe [*F*](#F))

> :bulb: Ob die Wiedergabe in Echtzeit läuft, hängt von der Auflösung, dem Codec, der Zeitleiste und Ihrem Computer ab.

<!-- TODO: Holger: Mindestwerte bestätigen (Windows-Version, DirectX 11, RAM, Grafikspeicher). -->


## *p.7* <a name="installation"></a> Installation

> 1. Schließen Sie alle Schnittprogramme.

> 2. Starten Sie das Setup mit einem Doppelklick und folgen Sie den Anweisungen.

> 3. Achten Sie darauf, dass in der Liste der Plugins Ihre Schnittprogramme markiert sind.

> 4. Starten Sie das Schnittprogramm. Die Mercalli-Plugins finden Sie im Ordner **proDAD** (siehe [*F*](#F)).

- Demoversion: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Upgrade von einer älteren Version: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


<div style="page-break-after: always;"></div>

## *p.8* <a name="activation"></a> Aktivierung und Lizenzen

### <a name="activation-steps"></a> Mercalli aktivieren

Nach dem Kauf erhalten Sie einen Aktivierungscode (Seriennummer), bei elektronischer Lieferung per E-Mail. So schalten Sie Mercalli frei:

> 1. Wenden Sie ein Plugin, für das Ihr Code gilt, auf einen Clip an.

> 2. Klicken Sie auf **Freischalten**. Die Schaltfläche steht in den Effekteinstellungen. Im Fenster des Plugins finden Sie den Punkt im Menü der grünen Schaltfläche neben dem Schriftzug.

> 3. Geben Sie den Aktivierungscode ein und klicken Sie auf **Aktivieren**. Die Prüfung dauert einige Sekunden.

> :exclamation: Für die Aktivierung braucht der Computer eine Internetverbindung. Schlägt sie fehl, prüfen Sie den Code und die Sicherheitseinstellungen (z. B. Firewall). Leicht zu verwechseln sind „1“ und „I“, „8“ und „B“ sowie „0“ und „O“.

### <a name="activation-scope"></a> Wofür gilt mein Code?

Ein Code schaltet alle Plugins frei oder eine Gruppe. Sie geben ihn nur einmal ein, in einem beliebigen Plugin der Gruppe.

| Code für | Schaltet frei |
|---|---|
| **Alle Plugins** | Alle Plugins der Sammlung |
| **Stabilizer** | Mercalli Pro, Mercalli RT, CMOS Fixr Pro |
| **Enhancer** | Picture Enhanzr, Denoisr |
| **Geometry** | Defishr, Spherixr (nur in EDIUS), siehe [eigene Anleitung](https://github.com/HolgerBurkarth/proDAD-Manuals/blob/main/Spherixr%20v6/de/proDAD_Projections.pdf) |

Außerdem gilt ein Code entweder für **ein Schnittprogramm** oder für **alle Schnittprogramme** auf Ihrem Computer. Auch dann genügt eine Eingabe.

> :bulb: Zeigt ein anderes Plugin nach der Aktivierung noch das Logo, starten Sie das Schnittprogramm neu. Codes für Mercalli 6 schalten Mercalli 7 nicht frei.

<!-- TODO: Holger: Aktivierung ohne Neustart ist gebaut, in Premiere noch nicht getestet; danach Hinweis zum Neustart prüfen. Defishr und Spherixr: nur Verweis auf die eigene Anleitung (Holger, 2027-01-01). -->


<div style="page-break-after: always;"></div>

### <a name="account"></a> Kundenkonto auf prodad.com

Legen Sie auf [www.prodad.com](https://www.prodad.com) ein Kundenkonto an, mit derselben E-Mail-Adresse wie beim Kauf. Unter **Mein Konto** › **Meine Käufe** finden Sie Ihre Produkte mit den Aktivierungscodes. Mit **Aktivierung zurücksetzen** wird ein Code wieder frei, etwa für einen neuen Computer. Das hilft auch bei der Meldung, dass der Code bereits auf einem anderen Computer aktiviert wurde.

- Konto anlegen und bestätigen: [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- Aktivierung selbst zurücksetzen: [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- Code verloren: [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

### <a name="demo-mode"></a> Demoversion erkennen

Ohne Aktivierung laufen die Plugins als Demoversion. Sie können alles ausprobieren, im Bild steht aber das Produktlogo. Der Schalter **Logo** ist dann gesperrt. Nach der Aktivierung schalten Sie das Logo ab.


<div style="page-break-after: always;"></div>

## *p.9* <a name="plugins"></a> Welches Plugin wofür?

**Mercalli** ist der Name der ganzen Sammlung. Im Schnittprogramm wählen Sie das einzelne Plugin:

| Plugin | Aufgabe | Analyse nötig? | Kapitel |
|---|---|---|---|
| **Mercalli Pro** | Der Stabilizer: beruhigt verwackelte Videos bestmöglich | ja | [*A*](#A) bis [*D*](#D) |

**Zusatz-Plugins**

| Plugin | Aufgabe | Analyse nötig? | Kapitel |
|---|---|---|---|
| **CMOS Fixr Pro** | Entfernt Wabbeln und Vibrationen eines CMOS-Sensors | nein, aber empfohlen | [*E.1*](#E.1) |
| **Mercalli RT** | Stabilisiert sofort, während Sie weiterarbeiten | nein | [*E.2*](#E.2) |
| **Picture Enhanzr** | Verbessert Kontrast, Helligkeit und Farbe | nein | [*E.3*](#E.3) |
| **Denoisr** | Verringert Bildrauschen, etwa in dunklen Aufnahmen | nein | [*E.4*](#E.4) |

**CMOS Fixr Pro** arbeitet auch ohne Analyse, mit ihr aber zuverlässiger. Klicken Sie dazu auf **Schätzen** (siehe [*E.1*](#E.1)). Für besonders schwierige Aufnahmen kombinieren Sie CMOS Fixr Pro und Mercalli Pro, siehe [*W.4*](#workshop-combine).

### <a name="pro-rt-sal"></a> Mercalli RT, Mercalli Pro oder Mercalli SAL?

| | So arbeitet es | Wann nehmen? |
|---|---|---|
| **Mercalli RT** | Stabilisiert sofort beim Abspielen, ohne Analyse. Es kennt nur die Bilder rund um die aktuelle Stelle. | Wenn es schnell gehen soll und die Aufnahme nur leicht wackelt |
| **Mercalli Pro** | Analysiert erst den ganzen Clip und kennt damit die gesamte Bewegung. Das macht es viel zuverlässiger und genauer. | Immer, wenn das Ergebnis von Mercalli RT nicht ausreicht |
| [**Mercalli SAL**](https://www.prodad.com/Mercalli-SAL-97864.html) | Eigenständiges Programm nur für die Stabilisierung, mit weiteren Funktionen, z. B. eigenen Kameraprofilen und einer intensiven CMOS-Korrektur | Wenn auch Mercalli Pro nicht ausreicht |

Mercalli SAL ist ein eigenes Produkt und nicht in den Plugins enthalten: [Mercalli SAL auf prodad.com](https://www.prodad.com/Mercalli-SAL-97864.html)


<div style="page-break-after: always;"></div>

**Welches Plugin gibt es in welchem Schnittprogramm?**

Alle stehen im Ordner **proDAD** und heißen überall gleich.

| Plugin | Premiere Pro, After Effects | OFX (DaVinci Resolve, VEGAS Pro, Filmora) | MAGIX | EDIUS | Corel VideoStudio |
|---|---|---|---|---|---|
| **Mercalli Pro** | ✓ | ✓ | ✓ | ✓ | ✓ |
| **CMOS Fixr Pro** | ✓ | ✓ | ✓ | ✓ | – |
| **Mercalli RT** | – | ✓ | ✓ | ✓ | ✓ |
| **Picture Enhanzr** | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Denoisr** | ✓ | ✓ | ✓ | ✓ | – |

<!-- TODO: Holger: Denoisr liegt im Setup bisher nur für EDIUS bei (setup4/po-*.cpp). Tabelle anpassen, falls er zum Verkaufsstart nicht für alle Programme erscheint. Namen aus dem v7-Quelltext, nicht im Schnittprogramm angesehen. -->


<div style="page-break-after: always;"></div>

# *p.10* <a name="MainUI"></a> Das Fenster von Mercalli Pro

![Mercalli Pro](./m/mainui.png "Mercalli Pro mit den Bereichen A bis D und dem Menü G")

+ [*A* Kamera](#A): Methode und Kameraoptik wählen
+ [*B* Stabilisierung](#B): analysieren und die Stärke einstellen
+ [*C* Ansicht](#C): Ergebnis, Vergleich und Diagramme
+ [*D* Feinabstimmung](#D): Bewegung, Rand, Perspektive und Bild
+ [*G* Hilfe, Info, Updates](#G): die grüne Menüschaltfläche

<div style="page-break-after: always;"></div>

**Kleines und großes Fenster**

![](./m/compact.png "Mercalli Pro in der kleinen Ansicht")

Für die meisten Clips reicht die kleine Ansicht mit Kamera und Stabilisierung. Der Schalter **Vergrößern** blendet Ansicht und Feinabstimmung ein. In MAGIX ist das Fenster immer groß.

**Schaltflächen unten**

| Schaltfläche | Wirkung |
|---|---|
| **Zurücksetzen** | Alle Einstellungen auf die Vorgaben von proDAD stellen |
| **Änderungen verwerfen** | Zurück zu dem Stand, der beim Öffnen des Fensters galt |
| **OK** | Einstellungen übernehmen und schließen |
| **Abbrechen** | Schließen, ohne die Änderungen zu übernehmen |

**Zurücksetzen** gibt es nur in Mercalli Pro, Mercalli RT und Picture Enhanzr. Die kleine Ansicht zeigt **Zurücksetzen** und **Änderungen verwerfen** nicht. Bei Mercalli RT fehlen in MAGIX beide; in Corel VideoStudio haben Mercalli RT und Picture Enhanzr kein **Änderungen verwerfen**.

> :bulb: In EDIUS steht **Schließen** statt **OK** und **Abbrechen**, denn dort gelten Änderungen sofort. Premiere Pro, After Effects und OFX-Programme wie DaVinci Resolve öffnen kein eigenes Fenster: Dort stehen dieselben Einstellungen direkt in den Effekteinstellungen, siehe [*F*](#F).


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Workshops

+ [*W.1* Schnellstart](#workshop-quick-start)
+ [*W.2* Ruhiger oder weniger Zoom?](#workshop-balance)
+ [*W.3* Action-Cam: die richtige Kameraoptik](#workshop-optics)
+ [*W.4* CMOS Fixr Pro und Mercalli Pro kombinieren](#workshop-combine)


## <a name="workshop-quick-start"></a> *W.1* Schnellstart

So beruhigen Sie einen verwackelten Clip. Wo Sie den Effekt in Ihrem Schnittprogramm finden, steht in Kapitel [*F*](#F).

![](./m/host-filter.png "Mercalli Pro auf einen Clip ziehen")

> 1. Öffnen Sie in den Effekten Ihres Schnittprogramms den Ordner **proDAD**.

> 2. Ziehen Sie **Mercalli Pro** auf den Clip. Im Videobild erscheint der Hinweis **Videoanalyse erforderlich**.

> 3. Klicken Sie in den Effekteinstellungen auf **Analysieren**. Danach ist der Clip stabilisiert. In einigen Schnittprogrammen geht das auch [von selbst](#auto-analysis).

> 4. Spielen Sie den Clip ab. Gefällt Ihnen das Ergebnis, sind Sie fertig.

> :exclamation: Action-Cam? Stellen Sie vor der Analyse die Kameraoptik ein, siehe [*W.3*](#workshop-optics).

> :bulb: Schneiden Sie den Clip vor der Analyse auf die gewünschte Länge. Kürzen können Sie ihn auch danach. Verlängern Sie ihn über den analysierten Bereich hinaus, ist eine neue Analyse nötig.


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

Action-Cams und starke Weitwinkel verzerren das Bild: Gerade Linien erscheinen gebogen, am Rand stärker als in der Mitte. Das nennt man Fischauge.

![](./m/fisheye.png "Links mit, rechts ohne Fischaugen-Verzerrung")

> :exclamation: Stellen Sie bei Aufnahmen mit Fischauge unbedingt die Kameraoptik in Mercalli Pro ein. Sonst stört die Verzerrung die Stabilisierung: Beim Verschieben und Drehen biegt sich das Bild sichtbar mit, und das Ergebnis wird deutlich schlechter.

> 1. Klicken Sie unter **Verwendete Kameraoptik** auf die Schaltfläche **Ohne Fischauge**.

> 2. Wählen Sie Ihre Kamera und den Bildwinkel, mit dem Sie gefilmt haben, z. B. „narrow“ für einen schmalen Bildwinkel.

> 3. Klicken Sie auf **Analysieren**. War der Clip schon analysiert, erscheint im Videobild der Hinweis **Videoanalyse erforderlich** mit dem Grund **Kameraoptik geändert**.

<div style="page-break-after: always;"></div>

![](./m/overlay.png "Hinweis im Videobild")

### <a name="defishr"></a> Kamera nicht in der Liste? Defishr SAL hilft

[**Defishr SAL**](https://www.prodad.com/DEFISHR-SAL-29801.html) ist ein eigenes Programm von proDAD, das Fischaugen-Verzerrungen aus Videos und Fotos entfernt. Damit erreichen Sie auch mit Kameras, die Mercalli Pro nicht kennt, ein sauberes Ergebnis:

> 1. **Objektiv vermessen:** Filmen Sie mit Ihrer Kamera einige Sekunden das Schachbrettmuster auf dem Monitor. Defishr SAL analysiert die Aufnahme und speichert ein Profil, das genau zu Ihrem Objektiv passt.

> 2. **Video entzerren:** Entfernen Sie mit diesem Profil in Defishr SAL das Fischauge und speichern Sie das Video.

> 3. **Stabilisieren:** Legen Sie Mercalli Pro auf das entzerrte Video. Die Kameraoptik bleibt auf **Ohne Fischauge**, denn die Verzerrung ist schon entfernt.

**Noch mehr mit Mercalli SAL:** Mercalli SAL übernimmt die Profile aus Defishr SAL direkt. Es entzerrt und stabilisiert dann in einem Schritt, und auf Wunsch bleibt der Fischaugen-Look erhalten. Die Plugins können eigene Profile nicht laden.

- Beschreibung und Beispiele: [Defishr SAL auf prodad.com](https://www.prodad.com/DEFISHR-SAL-29801.html)
- Zusammenspiel mit Mercalli SAL, mit Videoanleitung: [Mercalli SAL, Abschnitt Anleitungen](https://www.prodad.com/Mercalli-SAL-97864.html#anleitungen)
- YouTube: [Kameraprofile mit Defishr erstellen](https://www.youtube.com/watch?v=x_OHg9Ua3jU) (Tutorial zu Mercalli V6)


<div style="page-break-after: always;"></div>

## <a name="workshop-combine"></a> *W.4* CMOS Fixr Pro und Mercalli Pro kombinieren

Bei Vibrationen, etwa an einem Motorrad oder einer Drohne, wabbelt das Bild in sich. Eine Stabilisierung allein behebt das nicht. Entfernen Sie zuerst das Wabbeln, dann stabilisieren Sie.

> 1. Wenden Sie **CMOS Fixr Pro** auf den Clip an und wählen Sie die Vorlage **Präzise** (siehe [*E.1*](#E.1)).

> 2. Wenden Sie danach **Mercalli Pro** auf denselben Clip an.

> 3. Prüfen Sie die Reihenfolge in den Effekteinstellungen: **CMOS Fixr Pro** muss vor **Mercalli Pro** stehen.

> 4. Klicken Sie in Mercalli Pro auf **Analysieren**.

### <a name="combine-adobe"></a> Besonderheiten in Premiere Pro und After Effects

In beiden Programmen hat CMOS Fixr Pro keine Vorlagen. Wählen Sie dort die Methode **Wobble/Vibrationen (Präzise/GPU)**.

**Premiere Pro: den Clip verschachteln**

> 1. Wenden Sie **CMOS Fixr Pro** auf den Clip an.

> 2. Verschachteln Sie den Clip: Rechtsklick › **Verschachteln**.

> 3. Wenden Sie **Mercalli Pro** auf die Verschachtelung an und klicken Sie auf **Analysieren**.

**After Effects: beide Plugins auf dieselbe Ebene**

> 1. Wenden Sie erst **CMOS Fixr Pro**, dann **Mercalli Pro** auf die Ebene an.

> 2. Überlassen Sie die Analyse am besten der [automatischen Analyse](#auto-analysis). Sie berücksichtigt die Korrektur von CMOS Fixr Pro. Die Schaltfläche **Analysieren** geht auch, untersucht aber den Originalclip, und das Ergebnis kann etwas unruhiger sein.

> :bulb: Bei CMOS Fixr Pro steht in beiden Programmen der Text „CMOS Fixr Pro und Mercalli Pro auf demselben Clip: Bitte beachten Sie die Hinweise in der Hilfe“. Gemeint ist dieser Abschnitt.

<!-- TODO: Holger: Hinweistexte (2027-01-02) bestätigen. STAB-078 (HB7, Bau 2027-01-02 08:50, ein Clip): Premiere verschachtelt und direkt in Ordnung; After Effects auf derselben Ebene in beiden Reihenfolgen in Ordnung, automatische Analyse etwas ruhiger als der Knopf. -->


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


<div style="page-break-after: always;"></div>


## <a name="A.2"></a> *A.2* Verwendete Kameraoptik

Voreingestellt ist **Ohne Fischauge**. Das passt für die meisten Kameras.

> :exclamation: Biegen sich gerade Linien im Bild, etwa Hauswände oder der Horizont, hat die Aufnahme eine Fischaugen-Verzerrung. Wählen Sie dann hier unbedingt Kamera und Bildwinkel, sonst wird die Stabilisierung deutlich schlechter.

![](./m/fisheye.png "Links mit, rechts ohne Fischaugen-Verzerrung")

Wie Sie vorgehen und was hilft, wenn Ihre Kamera fehlt, steht in [*W.3*](#workshop-optics). Eigene Kameraprofile erstellen Sie mit [Defishr SAL](https://www.prodad.com/DEFISHR-SAL-29801.html).

Nach einem Wechsel analysieren Sie den Clip neu. Stellen Sie die vorige Optik wieder ein, gilt die alte Analyse sofort wieder.


<div style="page-break-after: always;"></div>

## <a name="A.3"></a> *A.3* Rolling-Shutter-Kompensation

Fast alle heutigen Kameras haben einen CMOS-Sensor. Er liest das Bild Zeile für Zeile aus. Bewegt sich die Kamera dabei, verzerrt sich das Bild (Rolling-Shutter-Effekt). Im verwackelten Video fällt das kaum auf, nach der Stabilisierung aber schon.

![](./m/rolling-shutter.png "Drei Arten von Rolling-Shutter-Fehlern, gestrichelt das unverzerrte Haus")

**Welcher Fall liegt bei Ihnen vor?** Spielen Sie den Clip langsam ab und achten Sie auf senkrechte Kanten wie Hauswände oder Masten:

| Das sehen Sie | Typische Ursache | Das hilft |
|---|---|---|
| **Einfach:** Das Bild wird schräg, Kanten bleiben gerade. | Schwenks, Gehen | **Rolling-Shutter-Kompensation** in Mercalli Pro. Sie ist voreingestellt. |
| **Stark:** Das Bild schlägt weite Wellen oder wird gestaucht und gedehnt. | Stöße, Fahrten, Motorrad | Das Plugin [**CMOS Fixr Pro**](#E.1), danach Mercalli Pro, siehe [*W.4*](#workshop-combine) |
| **Intensiv:** Feine, dichte Wellen laufen waagerecht und senkrecht durch das Bild. | Schnelle Vibrationen, z. B. durch Motor oder Propeller | Die **Intensive Reparatur** im eigenen Programm [Mercalli SAL](https://www.prodad.com/Mercalli-SAL-97864.html) |

> :bulb: Nicht sicher? Beginnen Sie mit dem einfachen Fall. Wabbelt das Bild nach der Stabilisierung noch, gehen Sie eine Stufe weiter.

Schalten Sie die Kompensation nur ab, wenn Ihre Kamera keinen CMOS-Sensor hat.

<!-- TODO: Holger: Fall „Intensiv“ – Ihr Satz endete bei „feinere Wellen in hrz. und“; gelesen als waagerecht und senkrecht. Ursachen in der Tabelle sind Beispiele. -->


## <a name="A.4"></a> *A.4* Kamera-Dynamik erhalten

Eingeschaltet bleiben gewollte Kamerabewegungen lebendig, etwa beim Mitgehen oder in Sportaufnahmen. Soll eine Aufnahme aus der Hand wie vom Stativ wirken, schalten Sie die Option aus (siehe auch [*D.6*](#extreme-values)).


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Mercalli Pro: Stabilisierung

![](./m/ui-b.png "Stabilisierung")

+ [*B.1* Analysieren](#B.1)
+ [*B.2* Stabiler oder weniger Zoom](#B.2)
+ [*B.3* Automatische Analyse](#auto-analysis)


## <a name="B.1"></a> *B.1* Analysieren

![](./m/analysis-required.png "Analyse ist erforderlich")

Mercalli Pro untersucht den Clip einmal Bild für Bild. Oben rechts im Bereich steht der Zustand:

- **Analyse ist erforderlich:** Die Schaltfläche **Analysieren** ist golden. Klicken Sie darauf. In einigen Schnittprogrammen analysiert Mercalli Pro auch von selbst, siehe [*B.3*](#auto-analysis).
- **Analysiert:** Der Clip ist stabilisiert. Mit **Neu analysieren** wiederholen Sie die Analyse.

Eine neue Analyse ist nötig, wenn Sie den Clip austauschen, ihn verlängern, die Bildrate des Projekts ändern oder Methode und Kameraoptik wechseln. Der Grund steht als Hinweis im Videobild (siehe [*X.1*](#messages)). Alle anderen Einstellungen wirken sofort.

> :bulb: Nach dem erneuten Öffnen eines Projekts bleibt der Clip stabilisiert, einige Regler sind aber gesperrt. In den Effekteinstellungen steht dann zum Beispiel **Gesperrt: Analysieren klicken**. Ein Klick auf **Analysieren** gibt sie wieder frei.

<div style="page-break-after: always;"></div>

## <a name="B.2"></a> *B.2* Stabiler oder weniger Zoom

Mit **+** und **−** stellen Sie die Stabilisierung ein, ohne einzelne Regler anzufassen. Jeder Klick ändert drei Einstellungen gemeinsam um einen kleinen Schritt: **Kameraschwenk glätten**, **Rollen - Ausgleichen** ([*D.1*](#D.1)) und **Zoom gegen Ränder** ([*D.2*](#D.2)). Sie sehen die Wirkung sofort, eine neue Analyse ist nicht nötig.

| Schaltfläche | Was passiert? | Wann klicken? |
|---|---|---|
| **+** (**stabiler**) | Die Bewegung wird stärker geglättet. Mercalli Pro darf dafür weiter in das Bild zoomen; am Rand geht mehr verloren. | Das Video wackelt noch |
| **−** (**weniger Zoom**) | Mercalli Pro zoomt weniger und zeigt mehr vom Originalbild. Die Bewegung wird dafür schwächer geglättet. | Es fehlt zu viel vom Bild, oder das Video wirkt zu starr |

So finden Sie die richtige Einstellung:

> 1. Spielen Sie eine besonders unruhige Stelle des Clips ab.

> 2. Klicken Sie ein- oder zweimal auf **+** oder **−** und spielen Sie die Stelle noch einmal ab.

> 3. Hören Sie auf, sobald das Bild ruhig genug ist. Mehr Stabilisierung kostet nur Bildausschnitt.

- **Prozentwert** zwischen den Schaltflächen: die Stärke der Stabilisierung, zusammengefasst aus den drei Einstellungen.
- **Ende erreicht:** Die Schaltfläche ist dann gesperrt. **+** geht absichtlich nicht bis zu den extremen Werten der Regler, siehe [*D.6*](#extreme-values).
- **Randmodus:** **+** und **−** ändern ihn nie. Unter dem Prozentwert steht **Ohne Rand** oder **Ränder können sichtbar sein** (siehe [*D.2*](#D.2)).
- **Aktueller Zoom:** der stärkste Zoom im Clip. Schwankt der Zoom, stehen in Klammern der kleinste und der größte Wert.
- **Pfeil neben Neu analysieren:** setzt die Einstellungen der Stabilisierung auf den Stand der letzten Analyse zurück.


<div style="page-break-after: always;"></div>

## <a name="auto-analysis"></a> *B.3* Automatische Analyse

Neu in Mercalli 7: Fehlt einem Clip die Analyse, holt Mercalli Pro sie in einigen Schnittprogrammen selbst nach. Während Sie mit Mercalli Pro arbeiten, steht dort ein **M** im Infobereich der Taskleiste (Tray), rechts unten neben der Uhr.

> :bulb: Windows versteckt neue Symbole oft. Klicken Sie dann auf den kleinen Pfeil **Ausgeblendete Symbole anzeigen**.

**So verhält sich Ihr Schnittprogramm in der [Voreinstellung](#auto-analysis-switches)**

| Schnittprogramm | Analysiert von selbst? | Wann? | **Nur beim Export** wählbar? |
|---|---|---|---|
| Premiere Pro (ab 2027) | ja | Sobald ein Bild in voller Auflösung berechnet wird, spätestens beim Export | ja, gilt für den Export über den Media Encoder |
| Adobe Media Encoder (ab 2027) | ja | Beim Export | ja |
| After Effects | ja | Sobald ein Bild in voller Auflösung berechnet wird, spätestens beim Rendern | nein |
| MAGIX | ja | Beim Export, nicht schon beim Einfügen des Effekts | nein |
| OFX (DaVinci Resolve, VEGAS Pro, Filmora) | nein | Klicken Sie vor dem Export auf **Analysieren** | nein |
| EDIUS, Corel VideoStudio | nein, ohne Symbol | Klicken Sie vor dem Export auf **Analysieren** | nein |

> :exclamation: In Premiere Pro und im Media Encoder klicken Sie bei Clips mit Halbbildern selbst auf **Analysieren**. Für Zeitlupe, Zeitraffer und Rückwärtslauf ist dort ein [Umweg](#premiere-speed) nötig.

Mercalli Pro merkt sich jede Analyse auf Ihrem Computer. Braucht derselbe Clip sie noch einmal, etwa nach dem erneuten Anwenden des Effekts, ist sie in wenigen Sekunden wieder da.


<div style="page-break-after: always;"></div>

### <a name="auto-analysis-window"></a> Das Fenster der Analyse

![](./m/tray-progress.png "Automatische Analyse mit Fortschritt")

> 1. Der Fortschritt mit der Nummer des Clips. Sie können währenddessen weiterarbeiten; nur MAGIX reagiert erst wieder, wenn die Analyse fertig ist.

> 2. Die Schalter legen fest, wann Mercalli Pro von selbst analysiert.

> 3. **Ausblenden** schließt nur das Fenster, die Analyse läuft weiter. **Abbrechen** beendet sie.

> 4. Ein Klick auf das **M** holt das Fenster zurück.

Nach der letzten Analyse nennt das Fenster die Anzahl der analysierten Clips und schließt sich nach etwa 20 Sekunden von selbst. Analysieren mehrere Schnittprogramme gleichzeitig, hat jedes ein eigenes Fenster.

> :bulb: Läuft ein Programm im Vollbild oder eine Präsentation, erscheint nur das **M**. Ein Klick darauf öffnet das Fenster.

<div style="page-break-after: always;"></div>

### <a name="auto-analysis-switches"></a> Ein- und ausschalten

![](./m/tray-menu.png "Menü mit der rechten Maustaste auf das Symbol M")

Klicken Sie mit der rechten Maustaste auf das **M** oder nutzen Sie die Schalter im Fenster:

| Automatisch analysieren | Nur beim Export | Wirkung |
|---|---|---|
| ein | aus | Analysiert, sobald ein Clip es braucht, auch in der Vorschau. Das ist die Voreinstellung. |
| ein | ein | Analysiert nur beim Export über den Adobe Media Encoder. Die Vorschau zeigt stattdessen einen Hinweis. |
| aus | gesperrt | Analysiert nur, wenn Sie auf **Analysieren** klicken. Das **M** ist blass. |

> :exclamation: Die Wahl gilt für alle Schnittprogramme auf Ihrem Computer. Mit **Nur beim Export** analysiert Mercalli Pro in After Effects und MAGIX nicht von selbst, weil es dort den Export nicht von der Vorschau unterscheiden kann. Klicken Sie dort auf **Analysieren**; das **M** ist dann blass. In OFX-Programmen ist es immer blass.


<div style="page-break-after: always;"></div>

### <a name="auto-analysis-use"></a> Wann ist sie nützlich, wann eher nicht?

| Nützlich | Eher nicht |
|---|---|
| **Viele Clips:** Sie legen Mercalli Pro auf alle Clips und exportieren. Jeder Clip wird der Reihe nach analysiert. | **Sie schneiden noch:** Verlängern Sie Clips, werden neue Analysen nötig. Schalten Sie die Automatik so lange aus oder wählen Sie **Nur beim Export**. |
| **Export ohne Aufsicht:** Kein Clip bleibt unbearbeitet, weil die Analyse vergessen wurde. | **Lange Clips:** Eine Analyse dauert entsprechend lange und kann Vorschau oder Export aufhalten. |
| **Normale Aufnahmen:** Die Voreinstellungen passen meist ohne Änderung. | **Aufnahmen mit Fischauge:** Stellen Sie zuerst die Kameraoptik ein ([*W.3*](#workshop-optics)). Sonst ist die Analyse vergeblich und muss wiederholt werden. |
| | **Schwierige Szenen:** Analysieren Sie von Hand und prüfen Sie das Ergebnis vor dem Export. |

### <a name="auto-analysis-cancel"></a> Wenn Sie abbrechen

![](./m/tray-canceled.png "Fenster nach dem Abbrechen")

- **Premiere Pro, Media Encoder:** Der Export endet mit einer Fehlermeldung (Fehlercode 512). Das ist gewollt: So entsteht kein Video, das nur teilweise stabilisiert ist.
- **MAGIX:** Der Export läuft weiter, die übrigen Clips zeigen einen Hinweis im Bild. Beenden Sie den Export in MAGIX selbst.

Damit das nicht wieder passiert, wählen Sie gleich im Fenster, wann Mercalli Pro von selbst analysieren soll.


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


<div style="page-break-after: always;"></div>

## <a name="C.2"></a> *C.2* Logo

Blendet das Produktlogo im Video ein, zum Beispiel für ein Vergleichsvideo. In der Demoversion ist das Logo immer sichtbar und der Schalter gesperrt.


## <a name="C.3"></a> *C.3* Diagramme

![](./m/chart-menu.png "Auswahl der Diagramme")

Ein Diagramm in der Vorschau zeigt die Bewegung über die Länge des Clips. So erkennen Sie, wo das Video unruhig ist und wie stark Mercalli Pro eingreift.

| Diagramm | Zeigt | Zugehöriger Regler |
|---|---|---|
| **Schwenk** | Verschiebung waagerecht (grün) und senkrecht (blau) | **Kameraschwenk glätten** ([*D.1*](#D.1)) |
| **Rollen** | Drehung des Bildes | **Rollen - Ausgleichen** ([*D.1*](#D.1)) |
| **Zoom** | Zoombewegung der Kamera | **Zoom - Ausgleichen** ([*D.3*](#D.3)) |
| **CMOS-Sensor** | Korrektur der CMOS-Fehler (grün und blau) und den Rest, der sich nicht korrigieren lässt (rot) | **Rolling-Shutter-Kompensation** ([*A.3*](#A.3)) |
| **X/Y-Achsen** | Kippen um die X-Achse (cyan) und die Y-Achse (violett) | **X-Achse** und **Y-Achse - Ausgleichen** ([*D.3*](#D.3)) |
| **Dynamische Skalierung** | den nötigen Zoom (orange), den verwendeten Zoom (petrol) und wie schnell er wechselt (gelb) | **Dynamische Skalierung** ([*D.2*](#D.2)) |

<div style="page-break-after: always;"></div>

**Beispiel: Diagramm „Schwenk“**

![](./m/chart.png "Diagramm Schwenk in der Vorschau, Beispiel")

> 1. Große Ausschläge: Hier wackelt das Video stark, Mercalli Pro greift kräftig ein.

> 2. Kleine Ausschläge: Hier ist das Video ruhig, es gibt wenig zu tun.

> 3. Die rote Linie zeigt die aktuelle Stelle im Clip.

Grün ist die waagerechte, Blau die senkrechte Verschiebung.

**Zoom-Timeline-Ansicht** vergrößert den Ausschnitt um die aktuelle Stelle. **Extra hohe Ansicht** zeigt das Diagramm höher an.


## <a name="C.4"></a> *C.4* Remap-Modus

Der Remap-Modus bestimmt, wie genau die Bildpunkte berechnet werden:

| Modus | Qualität | Tempo |
|---|---|---|
| **Kubisch** (Beste) | am schärfsten, Voreinstellung | am langsamsten |
| **Linear** | guter Mittelweg | schneller |
| **Nächster** | einfachste Berechnung | am schnellsten |

In MAGIX steht darunter, ob die Grafikkarte (GPU) oder der Prozessor (CPU) rechnet. In welchen Schnittprogrammen die Grafikkarte rechnet, steht unter [Grafikkarte nutzen](#gpu).


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Mercalli Pro: Feinabstimmung

Die Reiter rechts brauchen Sie nur, wenn **+** und **−** nicht genügen. Jede Änderung sehen Sie sofort in der Vorschau.

+ [*D.1* Bewegung](#D.1)
+ [*D.2* Rand](#D.2)
+ [*D.3* Perspektive](#D.3)
+ [*D.4* Bild](#D.4)
+ [*D.5* Info](#D.5)
+ [*D.6* Extreme Werte vermeiden](#extreme-values)


## <a name="D.1"></a> *D.1* Bewegung

![](./m/tab-movement.png "Reiter Bewegung")

- **Kameraschwenk glätten:** gleicht die Bewegung nach links, rechts, oben und unten aus. Dieser Regler hat die größte Wirkung. Weiter rechts wird das Video ruhiger.
- **Rollen - Ausgleichen:** gleicht das seitliche Kippen des Bildes aus. Schalten Sie es ab, wenn nur Schwenks beruhigt werden sollen.

> :exclamation: Vermeiden Sie bei beiden Reglern 100 %, siehe [*D.6*](#extreme-values).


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

- **Mit Kantenfarben auffüllen:** füllt sichtbare Ränder, statt sie schwarz zu lassen. Dafür werden die äußersten Bildpunkte waagerecht nach links und rechts sowie senkrecht nach oben und unten fortgesetzt. Im Bild oben markiert die gestrichelte Linie das echte Bild. Stört die Füllung, schalten Sie sie ab.
- **Zoom gegen Ränder:** wie weit Mercalli Pro zoomt, um Ränder zu verbergen. Bei sehr starkem Zoom wird das Bild unschärfer.
- **Dynamische Skalierung:** Bei 0 % ist der Zoom im ganzen Clip fast gleich. Höhere Werte lassen ihn schneller wechseln, sodass ruhige Stellen weniger Zoom brauchen.


<div style="page-break-after: always;"></div>

## <a name="D.3"></a> *D.3* Perspektive

![](./m/tab-perspective.png "Reiter Perspektive")

Diese Regler sind zunächst ausgeschaltet. Schalten Sie sie bei Bedarf einzeln ein:

- **X-Achse - Ausgleichen:** gleicht das Neigen der Kamera nach oben und unten aus.
- **Y-Achse - Ausgleichen:** gleicht das Drehen der Kamera nach links und rechts aus.
- **Zoom - Ausgleichen:** glättet ruckelige Zoomfahrten.

> :exclamation: Vermeiden Sie auch bei der X- und der Y-Achse 100 %, siehe [*D.6*](#extreme-values).


<div style="page-break-after: always;"></div>


## <a name="D.4"></a> *D.4* Bild

![](./m/tab-image.png "Reiter Bild")

- **Rotation:** dreht das ganze Bild, etwa um einen schiefen Horizont gerade zu stellen.
- **Bildgröße:** vergrößert oder verkleinert das Bild. Dieser Zoom kommt zum Zoom der Stabilisierung hinzu.


## <a name="D.5"></a> *D.5* Info

Zeigt Format, Bildrate und den verwendeten Bereich des Clips. Diese Angaben helfen auch dem Support.


## <a name="extreme-values"></a> *D.6* Extreme Werte vermeiden

Bei 100 % versucht Mercalli Pro, jede Bewegung vollständig zu entfernen, auch die gewollte. Das kostet sehr viel Bildausschnitt, und Schwenks wirken unnatürlich.

> :exclamation: Vermeiden Sie 100 % bei diesen Reglern:
> 
> - **Kameraschwenk glätten**
> - **Rollen - Ausgleichen** (Z-Achse)
> - **X-Achse - Ausgleichen** und **Y-Achse - Ausgleichen**

**Die Ausnahme:** Sie möchten ein extrem ruhiges Bild, als stünde die Kamera auf einem Stativ. Dann gehen Sie so vor:

> 1. Schalten Sie **Kamera-Dynamik erhalten** aus (siehe [*A.4*](#A.4)). Sonst bleibt ein Teil der Bewegung im Bild.

> 2. Stellen Sie die Regler auf 100 %.

> 3. Prüfen Sie den ganzen Clip. Geht zu viel vom Bild verloren, verringern Sie die Werte wieder.

Das gelingt nur, wenn die Kamera beim Filmen an einer Stelle blieb. Für Schwenks und Aufnahmen im Gehen eignet es sich nicht.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Zusatz-Plugins

+ [*E.1* CMOS Fixr Pro](#E.1)
+ [*E.2* Mercalli RT](#E.2)
+ [*E.3* Picture Enhanzr](#E.3)
+ [*E.4* Denoisr](#E.4)

Soweit vorhanden, arbeiten **Ansicht**, **Logo** und **Remap-Modus** wie in Mercalli Pro, siehe [*C*](#C).


## <a name="E.1"></a> *E.1* CMOS Fixr Pro

![](./m/cmos-fixr.png "CMOS Fixr Pro")

CMOS Fixr Pro entfernt Wabbeln, Wellen und Vibrationen, die beim zeilenweisen Auslesen eines CMOS-Sensors entstehen. Das Plugin stabilisiert nicht; das übernimmt danach Mercalli Pro (siehe [*W.4*](#workshop-combine)).

> :bulb: CMOS Fixr Pro braucht keine Analyse, arbeitet mit ihr aber zuverlässiger. Klicken Sie dazu auf **Schätzen**: Das Plugin untersucht den Clip und stellt die passende **Sensor-Geschwindigkeit** ein.

| Einstellung | Wirkung |
|---|---|
| Vorlage **Präzise** | Genaue Korrektur auf der Grafikkarte, braucht mehr Zeit |
| Vorlage **Superschnell** | Schnellere Korrektur auf der Grafikkarte, mit höherer Latenz |
| **Methode** | **Wobble/Vibrationen (Präzise/GPU)**, **Wobble/Vibrationen (Schnell/GPU)** oder **Schnellreparatur** |
| **Schneller (Höhere Latenz)** | Beschleunigt die schnelle Methode |
| **Sensor-Geschwindigkeit** | Wie schnell der Sensor das Bild ausliest. **Schätzen** ermittelt einen passenden Wert. Ein falscher Wert korrigiert zu viel oder zu wenig. |

<div style="page-break-after: always;"></div>

> :bulb: **Sphärische Videos (360°):** CMOS Fixr Pro arbeitet auch damit. Wählen Sie dann unbedingt die genaue Korrektur: die Vorlage **Präzise** oder die Methode **Wobble/Vibrationen (Präzise/GPU)**.

> :bulb: In MAGIX ist **Superschnell** voreingestellt, genauer arbeitet **Präzise**. In Premiere Pro und After Effects gibt es keine Vorlagen, dort wählen Sie direkt die **Methode**.

**Rand vermeiden** füllt Lücken, die durch die Korrektur entstehen:

- **Inpaint (Beste):** Bildteile aus Nachbarbildern, beste Qualität, mehr Rechenzeit
- **Spiegeln:** den Randbereich spiegeln
- **Wiederholen:** mit der Farbe der Bildkante füllen
- **Aus:** Rand bleibt schwarz


<div style="page-break-after: always;"></div>

## <a name="E.2"></a> *E.2* Mercalli RT

![](./m/mercalli-rt.png "Mercalli RT")

Mercalli RT stabilisiert sofort beim Abspielen, ohne Analyse.

> :bulb: Reicht das Ergebnis nicht aus, nehmen Sie statt Mercalli RT **Mercalli Pro**. Es analysiert den ganzen Clip und arbeitet dadurch viel zuverlässiger und genauer, siehe [Mercalli RT, Mercalli Pro oder Mercalli SAL?](#pro-rt-sal)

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

**Score** schätzt die gewählten Einstellungen ein: **Stabilität** steht für ein ruhiges Bild, **Echtzeitfähigkeit** für eine flüssige Wiedergabe. Höhere Werte sind besser.

<!-- TODO: Wertebereich von Score nicht belegt (Berechnung nicht im Quelltext gefunden). -->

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

## <a name="E.3"></a> *E.3* Picture Enhanzr

![](./m/picture-enhanzr.png "Picture Enhanzr")

Picture Enhanzr verbessert Kontrast und Helligkeit automatisch, passend zum jeweiligen Bild.

| Einstellung | Wirkung |
|---|---|
| **Vorlagen** | **Normal:** ausgewogene Helligkeit und ausgewogener Kontrast<br>**Intensiv:** kräftigere Dynamik |
| **Dynamik** | Verstärkt den Kontrast |
| **Helligkeit** | Macht das Video heller oder dunkler |
| **Sättigung** | Verstärkt oder verringert die Farben |
| **Kacheln** | Teilt das Bild für die Berechnung auf, z. B. in 6 x 6 Felder. So werden helle und dunkle Bereiche getrennt verbessert. Zu viele Felder können das Bild übersteuern. |
| **Sichere Farben** | Begrenzt die Farbwerte auf den Fernsehbereich 16 bis 235. Wirkt nur bei YUV-Videos. |

**In Premiere Pro und After Effects** finden Sie **Vorlagen**, **Dynamik**, **Helligkeit** und **Sättigung** in den Effekteinstellungen. **Kacheln** und **Sichere Farben** gibt es dort nicht.

- **Normal** und **Intensiv** stellen **Dynamik** und **Helligkeit** ein, Ihre **Sättigung** bleibt erhalten. Bei eigenen Werten zeigt **Vorlagen** einen Strich (**-**).
- Mit Keyframes an den Reglern ändern Sie die Werte im Verlauf des Clips. Setzen Sie Keyframes an den Reglern, nicht an **Vorlagen**.

> :bulb: Für **Dynamik** und **Helligkeit** sind in Premiere Pro, After Effects und OFX-Programmen 25 % der normale Wert. MAGIX, EDIUS und Corel VideoStudio zeigen denselben Wert als 50 %.

<!-- TODO: Regler in Premiere Pro und After Effects (Stand 2027-01-02, AC-009) erst im Konsolentest geprüft, in beiden Programmen noch nicht. -->


<div style="page-break-after: always;"></div>

## <a name="E.4"></a> *E.4* Denoisr

![](./m/denoisr.png "Denoisr")

Denoisr verringert Bildrauschen, etwa in Nachtaufnahmen, Innenräumen oder bei hoher ISO-Empfindlichkeit.

> 1. Wählen Sie eine der **Vorlagen** als Ausgangspunkt: **I** ist schwach, **II** die Voreinstellung, **III** kräftig und **IV** am stärksten.

> 2. Passen Sie bei Bedarf die Regler an, während der Clip läuft.

| Regler | Wirkung |
|---|---|
| **Luma-Bildrauschen (räumlich)** | Glättet Helligkeitsrauschen innerhalb eines Bildes, z. B. Körnung in Schatten |
| **Luma-Bewegungsrauschen (zeitlich)** | Mittelt Helligkeitsrauschen über mehrere Bilder und erhält so mehr Details |
| **Chroma-Bildrauschen (räumlich)** | Glättet Farbrauschen innerhalb eines Bildes, z. B. bunte Flecken |
| **Chroma-Bewegungsrauschen (zeitlich)** | Mittelt Farbrauschen über mehrere Bilder |

> :exclamation: Zu hohe räumliche Werte verwischen feine Details. Zu hohe zeitliche Werte können bei schnellen Bewegungen Nachzieheffekte erzeugen.

> :bulb: Die zeitlichen Regler beurteilen Sie nur bei laufender Wiedergabe richtig, nicht am Standbild.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Die Plugins im Schnittprogramm

Der Ablauf ist überall gleich: Effekt aus dem Ordner **proDAD** auf den Clip ziehen, Einstellungen öffnen, bei Mercalli Pro **Analysieren**. Die folgenden Tabellen zeigen, wo Sie die Einträge finden.

+ [*F.1* Adobe Premiere Pro und After Effects](#F.1)
+ [*F.2* OFX-Plugin (DaVinci Resolve, VEGAS Pro, Wondershare Filmora)](#F.2)
+ [*F.3* MAGIX Video Pro X und Video deluxe](#F.3)
+ [*F.4* Grass Valley EDIUS](#F.4)
+ [*F.5* Corel VideoStudio](#F.5)
+ [*F.6* Farbtiefe und Farbformate](#color-depth)

> :bulb: Welche Plugins und Versionen Ihr Schnittprogramm unterstützt, steht auf der Übersicht [Plugins je Schnittprogramm](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

<!-- TODO: Menüpfade und Umfang je Host mit 7.0 prüfen. Sie stammen aus der v6-Anleitung und der Vitascene-6-Anleitung. -->


## <a name="F.1"></a> *F.1* Adobe Premiere Pro und After Effects

Produktinfos: [proDAD für Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

| Schritt | Premiere Pro | After Effects |
|---|---|---|
| Ort | **Effekte** › **Videoeffekte** › **proDAD** | **Effekte und Vorgaben** › **proDAD** |
| Einfügen | Auf den Clip ziehen | Auf die Ebene ziehen |
| Einstellen | Clip anklicken › **Effekteinstellungen** | Ebene anklicken › **Effekteinstellungen** |

Farbtiefe und Farbformate stehen für alle Schnittprogramme unter [*F.6*](#color-depth).

### <a name="after-effects-memory"></a> Arbeitsspeicher in After Effects

After Effects hebt berechnete Bilder im Arbeitsspeicher auf. Bei der Analyse langer Clips kann das viel Speicher belegen.

> :bulb: So begrenzen Sie den Verbrauch: Reservieren Sie unter **Bearbeiten** › **Voreinstellungen** › **Arbeitsspeicher und CPU** mehr RAM für andere Anwendungen. Das Rendern wurde dadurch im Test nicht langsamer.

<!-- TODO: Gemessen auf HB7 (STAB-100, 2027-01-02, 60 s, 1080p): 35 statt 49 GB. Name der Voreinstellung laut deutscher Adobe-Hilfe, nicht im Programm angesehen. -->

<div style="page-break-after: always;"></div>

### <a name="premiere-analysis"></a> Analysieren und exportieren in Premiere Pro

> :exclamation: Stellen Sie in Premiere Pro vor der Analyse im Programmmonitor die Auflösung für Wiedergabe und Pause auf **Voll**. Sonst analysiert Mercalli Pro verkleinerte Bilder und wird ungenauer.

> :bulb: Alle Clips auf einmal analysieren: Legen Sie Mercalli Pro auf die Clips, klicken Sie in die Zeitleiste und drücken Sie <kbd>Enter</kbd>.

> :bulb: Haben Sie einen Clip nach der Analyse gekürzt oder seinen Inhalt verschoben, klicken Sie vor dem Export noch einmal auf **Analysieren**. Sonst kann in den ersten Bildern des Videos der Hinweis **Videoanalyse erforderlich** stehen.

### <a name="premiere-speed"></a> Rückwärtslauf, Zeitlupe und Zeitraffer in Premiere Pro

Clips, die rückwärts oder mit geändertem Tempo laufen, kann Mercalli Pro in Premiere Pro nicht direkt stabilisieren. Im Videobild steht dann ein [Hinweis](#messages). So geht es trotzdem:

> 1. Stellen Sie den Clip auf normales Tempo und vorwärts.

> 2. Stabilisieren Sie ihn mit Mercalli Pro.

> 3. Verschachteln Sie den Clip: Rechtsklick › **Verschachteln**.

> 4. Ändern Sie Tempo oder Richtung an der Verschachtelung.

<!-- TODO: Holger: Hinweistext „Mercalli Pro kann rückwärts laufende Clips nicht stabilisieren.“ bestätigen (Bau vom 2027-01-02, nicht installiert). Umweg für Rückwärtslauf gemessen, für Zeitlupe und Zeitraffer nicht. -->


<div style="page-break-after: always;"></div>

## <a name="F.2"></a> *F.2* OFX-Plugin

OFX (OpenFX) ist ein offener Standard für Videoeffekte. Dasselbe OFX-Plugin von Mercalli arbeitet deshalb in verschiedenen Schnittprogrammen, zum Beispiel in **DaVinci Resolve**, **VEGAS Pro** und **Wondershare Filmora**.

Produktinfos: [proDAD für DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html), [proDAD für VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| Schnittprogramm | Ort | Einfügen | Einstellen |
|---|---|---|---|
| **DaVinci Resolve** | Seite **Edit** › **Effects** › **Open FX** › **Filters** › **proDAD** | Auf den Clip ziehen | Clip anklicken › **Inspector** › **Effects** |
| **VEGAS Pro** | **Videoeffekte** › **Drittanbieter** | Auf den Clip ziehen | Das Effektsymbol im Clip anklicken |
| **Wondershare Filmora** | **Effekte** › **proDAD** | Auf den Clip ziehen | Clip anklicken, die Einstellungen stehen rechts |

<!-- TODO: Filmora: Menüpfade und Umfang im echten Programm prüfen. Bisher nur im Wondershare-Testhost geprüft (Mercalli Pro, CMOS Fixr Pro, Picture Enhanzr); Mercalli RT und Denoisr ohne Nachweis. -->

> :exclamation: Das OFX-Plugin analysiert nicht von selbst. Klicken Sie vor dem Export bei jedem Clip auf **Analysieren**, sonst steht der Hinweis **Videoanalyse erforderlich** im fertigen Video.

**Besonderheit in Wondershare Filmora**

- CMOS Fixr Pro arbeitet dort mit einem Versatz von ein bis zwei Bildern zum Ton. Nach einem Sprung in der Zeitleiste erscheint die Korrektur erst nach einigen Bildern; spielen Sie den Clip dazu ab.

**Besonderheiten in DaVinci Resolve**

- Weitere Einstellungen erscheinen, wenn Sie die erweiterten Einstellungen einblenden.
- Mit einer NVIDIA-Grafikkarte bleiben die Bilder für Mercalli Pro auf der Grafikkarte (siehe [Grafikkarte nutzen](#gpu)).
- Mercalli Pro analysiert immer den ganzen Quellclip. Sie können den Clip danach beliebig kürzen und wieder verlängern.


<div style="page-break-after: always;"></div>

## <a name="F.3"></a> *F.3* MAGIX Video Pro X und Video deluxe

Produktinfos: [proDAD für MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| Schritt | So geht es |
|---|---|
| Ort | **Effekte** › **Videofilter** › **proDAD** |
| Einfügen | Clip markieren, dann den Effekt anklicken |
| Einstellen | Alle Plugins haben ihre Regler in den Effekteinstellungen. Bei **Mercalli Pro** und **Mercalli RT** öffnet **Bearbeiten** zusätzlich das Fenster des Plugins. |
| Aktivieren | **Freischalten** in den Effekteinstellungen |


## <a name="F.4"></a> *F.4* Grass Valley EDIUS

Produktinfos: [proDAD für EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| Schritt | So geht es |
|---|---|
| Ort | **Effekt** › **Videofilter** › **proDAD** |
| Einfügen | Auf den Clip ziehen |
| Einstellen | Doppelklick auf den Eintrag in der **Informationspalette** |

> :exclamation: CMOS Fixr Pro arbeitet in EDIUS mit einem Versatz von ein bis zwei Bildern zum Ton. Die Korrektur erscheint erst, wenn Sie drei bis vier Bilder in Folge vorwärts gehen oder den Clip abspielen.


## <a name="F.5"></a> *F.5* Corel VideoStudio

| Schritt | So geht es |
|---|---|
| Ort | **FX** › **proDAD** |
| Einfügen | Auf den Clip ziehen |
| Einstellen | Doppelklick auf den Clip › **Effekt** › **Filter anpassen** |

Verfügbar sind **Mercalli Pro**, **Mercalli RT** und **Picture Enhanzr**.

<!-- TODO: Holger: Im v7-Quelltext gibt es Corel-Projekte. Erscheint Mercalli 7 auch für Corel VideoStudio? Wenn nicht, Abschnitt und Spalte in p.9 streichen. -->


<div style="page-break-after: always;"></div>

## <a name="color-depth"></a> *F.6* Farbtiefe und Farbformate

Die Tabelle zeigt, mit welcher Farbtiefe die Plugins arbeiten. Mehr Bit bedeuten feinere Abstufungen, etwa in Himmel und Verläufen.

| Schnittprogramm | Mercalli Pro | CMOS Fixr Pro | Mercalli RT | Picture Enhanzr | Denoisr |
|---|---|---|---|---|---|
| **After Effects** | 8, 16, 32 Bit | 8, 16, 32 Bit | – | 8, 16, 32 Bit | 8, 16, 32 Bit |
| **Premiere Pro** | 8, 16 Bit; 32 Bit auf der [Grafikkarte](#gpu) | 8 Bit | – | 8, 16 Bit | 8, 16 Bit |
| **OFX** (DaVinci Resolve, VEGAS Pro, Filmora) | 8, 32 Bit | 8 Bit | 8, 32 Bit | 8, 32 Bit | 8, 16, 32 Bit |
| **MAGIX** | 8 Bit; 16 Bit auf der [Grafikkarte](#gpu) | 8 Bit | 8 Bit | 8 Bit | 8 Bit |
| **EDIUS** | 8, 10 Bit | 8, 10 Bit | 8, 10 Bit | 8, 10 Bit | 8, 10 Bit |
| **Corel VideoStudio** | 8 Bit | – | 8 Bit | 8 Bit | – |

32 Bit steht für Gleitkomma (Float). Unterstützt ein Plugin die Farbtiefe des Projekts nicht, wandelt das Schnittprogramm das Bild für das Plugin um.

**Farbformate**

| Schnittprogramm | Format |
|---|---|
| **After Effects**, **OFX**, **MAGIX**, **Corel VideoStudio** | RGB |
| **Premiere Pro** | RGB. YUV-Material wie ProRes 422 verarbeiten die Plugins ohne Grafikkarte mit 8 Bit. |
| **EDIUS** | YUV |

<!-- TODO: Holger: Farbtiefen bestätigen. Stand: angemeldete Formate im v7-Quelltext (Januar 2027), nicht in jedem Schnittprogramm gemessen. Offen: 10 Bit in EDIUS (Testfälle ED-002/ED-004 für Mercalli noch nicht gelaufen), MAGIX ohne Grafikkarte, Denoisr 16 Bit in OFX. -->


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Hilfe, Info, Updates

Die grüne Schaltfläche neben dem Schriftzug öffnet ein Menü mit Hilfe, Tutorials, Mitteilungen und Informationen:

| Befehl | Wirkung |
|---|---|
| **Freischalten** | Aktivierungscode eingeben (siehe [*p.8*](#activation)). Steht nur in der Demoversion im Menü. |
| **Mitteilungen** | Neuigkeiten von proDAD. Die Zahl dahinter nennt die Anzahl der Mitteilungen. |
| **Tutorials** | Videos und Beispiele, sobald es welche gibt |
| **Hilfe** | Diese Anleitung öffnen, ebenso mit **?** in der Titelleiste |
| **Über** | Version und Lizenz anzeigen |
| **www.prodad.com** | Homepage öffnen |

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
| **Stabilisierungsmethode geändert** | Eine andere Methode ist gewählt |
| **Videoclip ausgetauscht** | Der Effekt liegt auf einem anderen Clip |
| **Neuer Bereich** oder **Neue Dauer** | Der Clip wurde verlängert oder die Bildrate hat sich geändert |
| **Halbbilder/progressiv geändert** | Das Halbbild-Verfahren wurde geändert |
| **Einstellungen geändert** | Andere Einstellungen als bei der letzten Analyse |

In allen Fällen hilft ein Klick auf **Analysieren**.

**Andere Hinweise**

| Hinweis | Lösung |
|---|---|
| **Gemischte Bildraten werden nicht unterstützt** | Projekt und Clip auf dieselbe Bildrate stellen. Bei geändertem Tempo in Premiere Pro hilft ein [Umweg](#premiere-speed). |
| **Mercalli Pro kann rückwärts laufende Clips nicht stabilisieren** (Premiere Pro) | Den Clip [verschachteln und dann umkehren](#premiere-speed) |
| **Stereoskopische Videos werden nicht unterstützt** | Ein normales 2D-Video verwenden |
| **GPU nicht verfügbar** (CMOS Fixr Pro) | Treiber der Grafikkarte aktualisieren oder als Methode **Schnellreparatur** wählen |
| **Unterschiedliche Bildraten** (CMOS Fixr Pro) | Auf **Schätzen** klicken, damit die Sensor-Geschwindigkeit wieder passt |
| **Vorschau nicht verfügbar** (CMOS Fixr Pro) | In der Zeitleiste um die angezeigte Zahl von Bildern vorwärts gehen |


<div style="page-break-after: always;"></div>

# <a name="troubleshooting"></a> *X.2* Probleme und Lösungen

| Problem | Lösung |
|---|---|
| Das Logo lässt sich nicht abschalten | Das Plugin ist noch nicht aktiviert, siehe [*p.8*](#activation) |
| Die Aktivierung schlägt fehl | Internetverbindung, Firewall und Schreibweise des Codes prüfen |
| Der Code gilt für andere Plugins | In einem [passenden Plugin](#activation-scope) eingeben |
| Das Bild ist zu stark gezoomt | Auf **−** klicken oder die [**Dynamische Skalierung**](#D.2) erhöhen |
| Am Rand erscheinen schwarze Flächen | Randmodus **Ohne Rand** wählen, siehe [*D.2*](#D.2) |
| Der Rand flimmert oder wirkt verschmiert | **Mit Kantenfarben auffüllen** ausschalten oder **Ohne Rand** wählen |
| Das Bild wabbelt nach der Stabilisierung | **Rolling-Shutter-Kompensation** einschalten; hilft das nicht, zuerst [CMOS Fixr Pro](#workshop-combine) anwenden |
| Das Bild biegt sich oder „schwimmt“ am Rand | Die Aufnahme hat ein Fischauge: [Kameraoptik einstellen](#workshop-optics) und neu analysieren |
| Mercalli RT beruhigt das Bild nicht genug | [Mercalli Pro](#pro-rt-sal) verwenden |
| Mercalli Pro beruhigt eine schwierige Szene nicht genug | Methode **AI** oder **AI+3D** wählen und neu analysieren. Reicht das nicht, hilft [Mercalli SAL](https://www.prodad.com/Mercalli-SAL-97864.html). |
| Der Export endet mit Fehlercode 512 | Die automatische Analyse wurde [abgebrochen](#auto-analysis-cancel). Clip analysieren und neu exportieren. |
| Premiere Pro zeigt einen H.264-Clip mit nicht quadratischen Pixeln (z. B. 1440 x 1080) nicht an | Nach der Analyse den Abspielkopf bewegen. Diese Clips brauchen die [Grafikkarte](#gpu): Rückwärts, mit geändertem Tempo oder ohne NVIDIA-Karte bleiben sie ohne Bild. Wandeln Sie den Clip dann vorher in quadratische Pixel um. |


# ⌨️ <a name="short-cuts"></a> *X.3* Tastatur und Maus

| Eingabe | Wirkung |
|:---|:---|
| <kbd>↑</kbd> ; <kbd>↓</kbd> im Zahlenfeld | Wert erhöhen / verringern |
| Mausrad über dem Zahlenfeld | Wert erhöhen / verringern |
| <kbd>Tab</kbd> | Zum nächsten Bedienelement springen |


