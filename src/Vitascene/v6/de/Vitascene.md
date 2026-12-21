<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
ENTWURF. Offene Punkte sind mit "TODO" markiert (HTML-Kommentare, im PDF unsichtbar).
Bilder: synthetisch erzeugt mit ../tools (siehe ../bildliste.md).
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

![](./m/splash.png "proDAD Vitascene 6 Startbildschirm")

Vitascene ist eine Software für Licht- und Videoeffekte. Sie läuft als eigenständiges Programm und als Plugin in vielen Schnittprogrammen, etwa Adobe Premiere Pro, DaVinci Resolve, EDIUS, MAGIX und VEGAS Pro. Sie wenden Vitascene als **Filter** auf einen Clip an oder als **Übergang** zwischen zwei Clips.

Fast 2.000 fertige Vorlagen stehen bereit: Film-Looks, Unschärfe und Bokeh, Lichtstrahlen und Glanzlichter, Effekte für Texte und Grafiken mit Alphakanal sowie Hunderte von Übergängen, von Wischblenden, Zooms und Verzerrungen bis zu über 300 Glitch-Effekten. Helligkeit, Kontrast und Farbe lassen sich anpassen und mit Keyframes über die Zeit steuern. Vitascene rechnet auf der Grafikkarte und zeigt die Vorschau in Echtzeit, auch bei hohen Auflösungen bis 8K.

Die Arbeitsweise ist einfach: Vorlage wählen, bei Bedarf anpassen, fertig.

Produktseite: [https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Link auf die Produktseite von Vitascene 6 umstellen, sobald es sie gibt. Einleitung nach den Angaben der V5-PRO-Seite (Stand 18.12.2026). -->

---

**Softwareentwickler:** Holger Burkarth<br>
**Autor des Handbuchs:** Holger Burkarth. Diese Dokumentation wurde unter Einsatz von KI verfasst.<br>
**Holger Burkarth im Netz:** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: LinkedIn-Link von Holger ergänzen. -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> Inhaltsverzeichnis

+ [*p.2* Über proDAD](#prodad)
+ [*p.3* Kontakt & Rechtliche Hinweise](#contact)
+ [*p.4* Neu in Vitascene 6](#new-features)
+ [*p.5* Systemanforderungen](#system-requirements)
+ [*p.6* Installation](#installation)
+ [*p.7* Aktivierung und Lizenzen](#activation)
+ [*p.8* Haupt-Benutzeroberfläche](#MainUI)
+ [*W* Workshops](#workshops)
+ [*A* Navigation](#A)
+ [*B* Effekt anpassen](#B)
+ [*C* Vorschau](#C)
+ [*D* Zeitleiste und Keyframes](#D)
+ [*E* Projekt und Einstellungen](#E)
+ [*F* Vitascene im Schnittprogramm](#F)
+ [*G* Hilfe, Info, Updates](#G)
+ [*X.1* Tastenkürzel](#short-cuts)
+ [*X.2* Übersicht der Effektpakete](#effect-packs)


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

**Vitascene** ist ein proprietäres Softwareprodukt, das von der proDAD GmbH entwickelt und vertrieben wird. Copyright © 2027 proDAD GmbH. Alle Rechte vorbehalten. Die Nutzung der Software unterliegt den Lizenzbedingungen der proDAD GmbH. Alle genannten Produkte und Marken sind Marken ihrer jeweiligen Eigentümer.

### Lizenzvereinbarung

- **Installation:** Mit der Installation der Software erklären Sie sich mit den Copyright-Bedingungen, der Lizenzvereinbarung und dem Lizenzierungsverfahren einverstanden.
- **Nutzung:** Die proDAD GmbH gewährt Ihnen das Recht, dieses Produkt für den vorgesehenen Zweck auf einem Computer zu nutzen.
- **Haftung:** Der Haftungsumfang für jegliche Ansprüche ist auf den Ersatz oder den Kaufpreis des Produkts beschränkt. Die proDAD GmbH und ihre Lizenznehmer haften nicht für Schäden, die aus der Unmöglichkeit der Nutzung dieses Produkts entstehen.
- **Dokumentation:** Die Anleitung wurde mit größter Sorgfalt erstellt; proDAD übernimmt jedoch keine Verantwortung für die Folgen unrichtiger Angaben oder Informationen. Technische und optische Änderungen vorbehalten.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Deutschland * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Neu in Vitascene 6

Gegenüber Vitascene 5 hat sich vor allem unter der Haube viel getan:

- **Schneller durch die Grafikkarte:** Vitascene rechnet jetzt mit Direct3D 11. Wo das Schnittprogramm es erlaubt, tauscht Vitascene die Bilder direkt auf der Grafikkarte aus (z. B. CUDA in Adobe Premiere Pro, OpenCL oder CUDA in DaVinci Resolve). Die Vorschau und der Export werden dadurch deutlich schneller.
- **Höhere Farbtiefe:** In Premiere Pro, DaVinci Resolve und VEGAS Pro verarbeitet Vitascene Bilder auch mit 32 Bit Fließkomma.
- **Neue Schnittprogramme:** Vitascene läuft jetzt auch in Wondershare Filmora und in aktuellen Versionen der bekannten Schnittprogramme (siehe [*F* Vitascene im Schnittprogramm](#F)).
- **Vorlagen direkt in Premiere Pro:** Alle 1.972 Vorlagen stehen im Effektfenster von Premiere Pro unter **Vorgaben** › **Vitascene** bereit, jede mit Vorschaubild (siehe [*F.1.1*](#F.1.1)).
- **Überarbeitete Oberfläche:** dunkles, ruhigeres Design, neue Symbole und eine Suche in den Vorlagen.

<!-- TODO: Prüfen, ob die neue Oberfläche (intui-Stil, Vorlagensuche) in 6.0 erscheint oder erst später. -->


## *p.5* <a name="system-requirements"></a> Systemanforderungen

- Windows 10 oder 11, 64 Bit
- Grafikkarte mit Direct3D 11
- Eines der unterstützten Schnittprogramme (siehe [*F*](#F))

Aktuelle Angaben finden Sie auf der [Produktseite](https://www.prodad.com/VitaScene-V5-PRO-103685.html).

<!-- TODO: Mindestwerte für RAM und Grafikspeicher ergänzen. -->


## *p.6* <a name="installation"></a> Installation

Das Setup installiert Vitascene und richtet die Plugins für alle gefundenen Schnittprogramme ein. Starten Sie das Schnittprogramm danach neu, damit es die Vitascene-Effekte findet.

- Demoversion: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Upgrade von einer älteren Version: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> Aktivierung und Lizenzen

### <a name="activation-steps"></a> Vitascene aktivieren

Nach dem Kauf erhalten Sie einen Aktivierungscode (Seriennummer), bei elektronischer Lieferung per E-Mail. So schalten Sie Vitascene frei:

> 1. Starten Sie Vitascene, als eigenständiges Programm oder als Plugin aus dem Schnittprogramm.

> 2. Wählen Sie im Menü **Hilfe** den Punkt **Aktivieren...**.

![Menü Hilfe mit dem Punkt Aktivieren](./m/activate-menu.png)

> 3. Geben Sie den Aktivierungscode ein und klicken Sie auf **Aktivieren**.

> :exclamation: Für die Aktivierung braucht der Computer eine Internetverbindung. Schlägt sie fehl, prüfen Sie den Code und die Sicherheitseinstellungen (z. B. Firewall) und versuchen Sie es erneut.

Ein Aktivierungscode gilt für das eigenständige Programm und für alle Plugins. Er ist auf einem Computer aktiv. Wenn Sie Vitascene auf einen anderen Computer umziehen möchten, setzen Sie die Aktivierung in Ihrem Kundenkonto zurück (siehe unten) und aktivieren Vitascene auf dem neuen Computer mit demselben Code.

### <a name="account"></a> Kundenkonto auf prodad.com

Legen Sie auf [www.prodad.com](https://www.prodad.com) ein Kundenkonto an, mit derselben E-Mail-Adresse wie beim Kauf. Bestätigen Sie das Konto über den Link in der E-Mail „proDAD: Bitte bestätigen Sie Ihr Konto“. Danach finden Sie oben rechts unter **Mein Konto** › **Meine Käufe**:

- alle gekauften Produkte mit ihren Aktivierungscodes,
- bei jedem Code die Schaltfläche **Aktivierung zurücksetzen**. Damit wird der Code wieder frei, etwa für einen neuen oder neu eingerichteten Computer.

- Konto anlegen und bestätigen: [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- Aktivierung selbst zurücksetzen: [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- Code verloren: [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

Haben Sie vom Support eine Lizenzdatei erhalten, laden Sie sie über **Hilfe** › **Lizenzdatei laden ...**.

<!-- TODO: Aktivierungsdialog von 6.0 prüfen (Beschriftung der Felder und Schaltflächen, erscheint er beim ersten Start automatisch?). -->

### <a name="demo-mode"></a> Demoversion erkennen

Ohne Aktivierung läuft Vitascene als Demoversion. Alle Effekte lassen sich ausprobieren, das Ergebnis im Schnittprogramm trägt aber ein Wasserzeichen. Die Demoversion erkennen Sie an:

- **Titelleiste:** Hinter dem Programmnamen steht **[nicht registriert]**.
- **Info-Fenster:** Unter **Hilfe** › **Über Vitascene ...** steht **Noch nicht registriert !** statt Ihres Namens als Lizenznehmer.
- **Wasserzeichen** im Vorschaubild und im exportierten Video.

Nach der Aktivierung verschwinden diese Hinweise.

### <a name="licenses"></a> Lizenzen: Full und LE

| | Full | LE |
|---|---|---|
| Vorlagen | alle 1.972 (294 Filter, 1.678 Übergänge) | eine Auswahl (bei Vitascene 5: über 320) |
| Eigenständiges Programm und Plugins | ja | ja |
| DaVinci Resolve: Vitascene mit eigenem Fenster, Vorlagen anpassbar | ja | nein |

Preise und den genauen Umfang finden Sie auf der [Produktseite](https://www.prodad.com/VitaScene-V5-PRO-103685.html). Ihre gekauften Lizenzen und Codes sehen Sie in Ihrem [Kundenkonto](#account).

### <a name="vitascene-ofx"></a> Vitascene und Vitascene OFX

Neben Vitascene (Full und LE) gibt es das eigene Produkt **Vitascene OFX** für DaVinci Resolve und VEGAS Pro. Es wird separat gekauft und installiert.

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| Was Sie bekommen | ein Effekt, der das Vitascene-Fenster öffnet; dort wählen Sie die Vorlage und passen sie an | jede Vorlage als eigener, fertiger Effekt im Schnittprogramm (in Resolve 51 Gruppen) |
| Anpassen | Vorlage frei anpassbar, mit Keyframes | nur die Einstellungen des Schnittprogramms, kein Vitascene-Fenster |
| Eigenständiges Programm | ja | nein |
| Schnittprogramme | alle in Kapitel [*F*](#F) | DaVinci Resolve, VEGAS Pro |
| Produktseite | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

Diese Anleitung beschreibt Vitascene. Die fertigen Effekte von Vitascene OFX (auch „Instant-FX“ genannt) sind darin nicht enthalten.

<!-- TODO: Holger fragen: Umfang von LE in 6.0 (Anzahl Vorlagen, Pakete), Verhalten nicht enthaltener Vorlagen (ausgeblendet oder mit Wasserzeichen/"SHOP"), Upgrade-Weg LE -> Full, Resolve-Edit-Plugin mit LE. -->


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> Haupt-Benutzeroberfläche

Vitascene öffnet sich aus dem Schnittprogramm in einem eigenen Fenster. Die Stand-alone-Version hat dieselbe Oberfläche.

![Hauptfenster](./m/mainui.png "Vitascene 6 Hauptfenster mit den Bereichen A bis G")

+ [*A* Navigation](#A): Bereiche und Seiten von Vitascene wählen
+ [*B* Effekt anpassen](#B): Vorlagen auswählen und Regler einstellen
+ [*C* Vorschau](#C): das Ergebnis sehen
+ [*D* Zeitleiste und Keyframes](#D): abspielen, Zeitpunkt wählen, Änderungen über die Zeit
+ [*E* Projekt und Einstellungen](#E): Menüleiste und Symbolleiste
+ [*F* Vitascene im Schnittprogramm](#F): Effekt einfügen und zurückkehren
+ [*G* Hilfe, Info, Updates](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Workshops

+ [*W.1* Schnellstart](#workshop-quick-start)
+ [*W.2* Filter mit Keyframes animieren](#workshop-keyframes)
+ [*W.3* Übergang anpassen](#workshop-transition)
+ [*W.4* Eigene Vorlage speichern](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* Schnellstart

So legen Sie einen Vitascene-Filter auf einen Clip. Als Beispiel dient Adobe Premiere Pro; in anderen Schnittprogrammen finden Sie die Einträge an der Stelle, die in Kapitel [*F*](#F) steht.

> :exclamation: Die Workshops nutzen das Vitascene-Fenster. In DaVinci Resolve nutzen Sie dafür den Effekt **Vitascene v6** (siehe [*F.4*](#F.4)). In Wondershare Filmora wählen Sie die Vorlagen direkt im Schnittprogramm aus und passen sie nicht weiter an (siehe [*F.6*](#F.6)).

> :bulb: In Premiere Pro geht es noch schneller: Ziehen Sie eine Vorlage direkt aus **Vorgaben** › **Vitascene** auf den Clip (siehe [*F.1.1*](#F.1.1)).

> 1. Ziehen Sie den Effekt **Vitascene** aus den Videoeffekten (Ordner **proDAD**) auf einen Clip in der Zeitleiste.


> 2. Öffnen Sie Vitascene über die Schaltfläche in den Effekteinstellungen des Clips.

> 3. Wählen Sie oben in der Vorlagenliste eine Gruppe, z. B. **Film Look**. Ein Klick auf ein Vorschaubild zeigt den Effekt sofort in der [*C* Vorschau](#C).

![](./m/workshop-quickstart-2.png "Vorlage auswählen")

> :bulb: Mit dem Suchfeld über den Vorlagen finden Sie Effekte nach Namen, z. B. „Herz“.

> 4. Passen Sie den Effekt bei Bedarf an, z. B. Helligkeit oder Stärke (siehe [*B* Effekt anpassen](#B)).

> 5. Kehren Sie mit <kbd>F12</kbd> oder mit der Schaltfläche **zurück zum Schnittprogramm** zurück. Vitascene speichert die Einstellungen dabei automatisch im Clip.

![](./m/workshop-quickstart-3.png "Zurück zum Schnittprogramm")

Um den Effekt später zu ändern, öffnen Sie Vitascene erneut über die Effekteinstellungen des Clips.


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* Filter mit Keyframes animieren

Ein Effekt muss nicht über die ganze Länge gleich bleiben. Mit Keyframes lassen Sie ihn z. B. langsam einblenden. Beispiel: Lichtstrahlen (**Rays**), die hinter einem Titel stärker werden.

> 1. Wenden Sie Vitascene auf den Clip an und wählen Sie eine Vorlage aus der Gruppe **Text/Logo + Rays** (siehe [*W.1*](#workshop-quick-start)).

> 2. Schalten Sie unter der Zeitleiste **Keyframes** ein.

![](./m/workshop-keyframes-1.png "Keyframes einschalten")

> 3. Setzen Sie den Zeitcursor an den Anfang. Ziehen Sie den Regler für die Intensität der Strahlen auf einen kleinen Wert. Vitascene legt dort automatisch einen Keyframe an.

> 4. Setzen Sie den Zeitcursor etwa in die Mitte und ziehen Sie denselben Regler auf einen hohen Wert. Ein zweiter Keyframe entsteht.

![](./m/workshop-keyframes-2.png "Zwei Keyframes in der Zeitleiste")

> 5. Spielen Sie den Effekt ab (<kbd>Leertaste</kbd> oder Wiedergabeschaltfläche). Die Strahlen werden zwischen den beiden Keyframes stetig stärker.

> 6. Kehren Sie mit <kbd>F12</kbd> zum Schnittprogramm zurück.

> :bulb: Einen Keyframe entfernen Sie, indem Sie den Zeitcursor darauf setzen und <kbd>Entf</kbd> drücken. Mehr dazu in [*D.3*](#D.3).


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* Übergang anpassen

> 1. Ziehen Sie **Vitascene** aus den Übergängen des Schnittprogramms zwischen zwei Clips (siehe [*F*](#F)).

> 2. Öffnen Sie Vitascene über die Einstellungen des Übergangs.

> 3. Wählen Sie eine Gruppe aus der **Transition Group**, z. B. **Shape Wipes**, und klicken Sie auf eine Vorlage.

![](./m/workshop-transition-1.png "Übergangsvorlage auswählen")

> 4. Spielen Sie den Übergang in der Vorschau ab. In der Zeitleiste sehen Sie, wie Clip A in Clip B übergeht.

> 5. Ändern Sie z. B. die Farbe des Lichts oder die Weichheit der Kante in den Reglern (siehe [*B*](#B)).

> 6. Kehren Sie mit <kbd>F12</kbd> zum Schnittprogramm zurück.

> :exclamation: Die Länge des Übergangs bestimmt das Schnittprogramm. Ändern Sie sie dort, nicht in Vitascene.


## <a name="workshop-own-preset"></a> *W.4* Eigene Vorlage speichern

Haben Sie einen Effekt nach Ihrem Geschmack eingestellt, speichern Sie ihn als eigene Vorlage und verwenden ihn in anderen Clips wieder.

> 1. Stellen Sie den Effekt fertig ein.

> 2. Speichern Sie ihn in der Vorlagenliste als neue Vorlage und geben Sie ihr einen Namen.

> 3. In einem anderen Clip finden Sie die Vorlage in derselben Liste und wenden sie mit einem Klick an.

<!-- TODO: Genauen Weg zum Speichern einer eigenen Vorlage in der neuen Oberfläche prüfen (Schaltfläche, Ordner, Gruppe anlegen). -->


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Navigation

![](./m/ui-a.png "Navigation")

Links im Fenster wählen Sie, woran Sie gerade arbeiten. Die Navigation zeigt Vitascene wahlweise als:

- **Struktur:** die Seiten in der Reihenfolge, in der man üblicherweise arbeitet.
- **Gliederung:** alle Bestandteile des aktuellen Effekts als Baum.

Umschalten können Sie unten in der Navigation.

+ [*A.1* Bereiche](#A.1)
+ [*A.2* Zurück und Vorwärts](#A.2)


## <a name="A.1"></a> *A.1* Bereiche

| Bereich | Wozu |
|---|---|
| **Filter-Vorlagen** | Vorlagen auswählen (in einem Übergang die Übergangsvorlagen) |
| **Video A** / **Video B** | Quelle des Effekts; im Schnittprogramm das Video des Clips |
| **Filter** | Die Regler des eigentlichen Effekts, siehe [*B*](#B) |
| **Farbkorrektur** | Helligkeit, Kontrast, Farbe, Farbton, Gamma |
| **Vorschau** | Eine berechnete Vorschau erstellen, siehe [*C.3*](#C.3) |
| **Exportieren** | Animation oder Einzelbilder ausgeben, siehe [*E.2*](#E.2) |
| **Einstellungen** | Siehe [*E.3*](#E.3) |
| **Zuletzt geöffnete Projekte** | Ein früheres Projekt öffnen |

<!-- TODO: Bereichsnamen mit der deutschen Oberfläche von 6.0 abgleichen (Schnellstart, Übersicht, Bearbeiten). -->


## <a name="A.2"></a> *A.2* Zurück und Vorwärts

Wie in einem Webbrowser springen Sie mit **Zurück** und **Vorwärts** zwischen den zuletzt besuchten Seiten. Beide Befehle finden Sie im Menü **Extras**.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Effekt anpassen

![](./m/ui-b.png "Vorlagen und Regler")

Oben sehen Sie die Vorlagen, darunter die Regler des gewählten Effekts. Jede Vorlage ist ein vollständiger Effekt; die Regler verändern ihn.

+ [*B.1* Vorlage wählen](#B.1)
+ [*B.2* Regler bedienen](#B.2)
+ [*B.3* Quelle: Video A und Video B](#B.3)
+ [*B.4* Farbkorrektur](#B.4)
+ [*B.5* Effekt aussetzen](#B.5)


## <a name="B.1"></a> *B.1* Vorlage wählen

- Über die Liste oben wählen Sie eine Gruppe, z. B. **Film Look** oder **Sparkle**. Mit dem Pfeil daneben gelangen Sie zur übergeordneten Gruppe.
- Ein Klick auf ein Vorschaubild wendet die Vorlage an. Die gewählte Vorlage ist farbig umrandet.
- Das Suchfeld findet Vorlagen nach ihrem Namen.
- Die Ansicht der Liste (große oder kleine Symbole, Liste) wählen Sie mit der Schaltfläche rechts oben.

> :bulb: Unter den Vorlagen sitzt ein Regler **Spezialisierung**. Er zeigt für die gewählte Vorlage die wichtigsten Regler gesammelt an, ohne dass Sie die Seiten wechseln müssen.

<!-- TODO: Regler "Spezialisierung" in 6.0 prüfen; ggf. streichen. -->


## <a name="B.2"></a> *B.2* Regler bedienen

![](./m/slider.png "Regler mit Feldern für Minimum, Neutralwert und Maximum")

Jeder Regler hat neben dem Schieber drei Schaltflächen und ein Zahlenfeld:

- **Schieber ziehen:** Wert grob ändern.
- **Linke und rechte Schaltfläche:** springt auf den kleinsten bzw. größten üblichen Wert.
- **Mittlere Schaltfläche (z. B. „0 %“ oder „neutral“):** setzt den Regler auf den Ausgangswert zurück.
- **Zahlenfeld:** Wert genau eintippen; die kleinen Pfeile daneben ändern ihn schrittweise.

Ist **Keyframes** eingeschaltet, legt jede Änderung am aktuellen Zeitpunkt einen Keyframe an (siehe [*D.3*](#D.3)).


## <a name="B.3"></a> *B.3* Quelle: Video A und Video B

Im Schnittprogramm ist **Video A** der Clip, auf dem der Filter liegt. Bei einem Übergang ist **Video A** der erste und **Video B** der zweite Clip. Normalerweise müssen Sie hier nichts einstellen.

Unter **Füllart** können Sie statt des Videos auch eine **Uni-Farbe** oder eine **Grafik / Animation** verwenden, z. B. um ein Logo mit einem Effekt zu versehen.


## <a name="B.4"></a> *B.4* Farbkorrektur

Mit **Helligkeit**, **Kontrast**, **Farbe** (Sättigung), **Farbton** und **Gamma** passen Sie das Ergebnis an Ihr Video an. Die mittlere Schaltfläche **neutral** setzt jeden Wert zurück.


## <a name="B.5"></a> *B.5* Effekt aussetzen

Halten Sie die Schaltfläche **Effekt aussetzen** über der Vorschau gedrückt, sehen Sie das Video ohne Effekt. So vergleichen Sie schnell vorher und nachher.


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Vorschau

![](./m/ui-c.png "Vorschau")

Die Vorschau zeigt das Ergebnis am aktuellen Zeitpunkt. Darüber stehen die Zeitposition und der Name der gewählten Vorlage.

+ [*C.1* Größe der Anzeige](#C.1)
+ [*C.2* Darstellungsqualität](#C.2)
+ [*C.3* Berechnete Vorschau](#C.3)


## <a name="C.1"></a> *C.1* Größe der Anzeige

Das Feld mit der Prozentzahl in der Symbolleiste (z. B. **50%**) bestimmt, wie groß das Bild angezeigt wird. Alternativ ändern Sie die Größe mit <kbd>+</kbd> und <kbd>-</kbd>.


## <a name="C.2"></a> *C.2* Darstellungsqualität

Im Menü **Anzeige** wählen Sie zwischen **gering**, **mittel**, **gut** und **hochwertig**. Eine geringere Qualität macht die Vorschau flüssiger; auf das Ergebnis im Schnittprogramm hat sie keinen Einfluss.


## <a name="C.3"></a> *C.3* Berechnete Vorschau

Ist ein Effekt zu aufwendig, um ihn flüssig abzuspielen, berechnen Sie über **Vorschau** in der Navigation eine Vorschau-Animation. Sie läuft anschließend in voller Geschwindigkeit.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Zeitleiste und Keyframes

![](./m/ui-d.png "Wiedergabe und Zeitleiste")

+ [*D.1* Wiedergabe](#D.1)
+ [*D.2* Zeitleiste](#D.2)
+ [*D.3* Keyframes](#D.3)


## <a name="D.1"></a> *D.1* Wiedergabe

Die mittlere Schaltfläche startet und stoppt die Wiedergabe, die beiden äußeren springen an den Anfang bzw. ans Ende. Die Zeile darunter zeigt die aktuelle Position, die erreichte Bildrate und den abgespielten Bereich, z. B. „Play: 1,43 (46 fps) von 0,0 bis 2,0“.


## <a name="D.2"></a> *D.2* Zeitleiste

Die Zeitleiste steht für die Länge des Effekts. Der rote senkrechte Strich ist der Zeitcursor; ziehen Sie ihn, um einen Zeitpunkt zu wählen. Die beiden Marken an den Enden begrenzen den Bereich, der abgespielt wird.

> :exclamation: Im Schnittprogramm bestimmt der Clip bzw. der Übergang die Länge. Sie lässt sich in Vitascene nicht ändern.


## <a name="D.3"></a> *D.3* Keyframes

Mit Keyframes ändern Sie einen Effekt über die Zeit.

- **Einschalten:** Häkchen **Keyframes** unter der Zeitleiste.
- **Setzen:** Zeitcursor auf den gewünschten Zeitpunkt, dann einen Regler ändern. Der Keyframe erscheint als Raute in der Zeitleiste.
- **Ändern:** Zeitcursor auf den Keyframe setzen und Regler verstellen.
- **Löschen:** Zeitcursor auf den Keyframe setzen und <kbd>Entf</kbd> drücken.

Zwischen zwei Keyframes berechnet Vitascene die Werte selbst, der Effekt ändert sich also gleichmäßig. Ist **Keyframes** ausgeschaltet, gilt jede Änderung für die ganze Länge.

Ein Beispiel Schritt für Schritt zeigt der Workshop [*W.2*](#workshop-keyframes).


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Projekt und Einstellungen

![](./m/ui-e.png "Menüleiste und Symbolleiste")

+ [*E.1* Projekt](#E.1)
+ [*E.2* Exportieren](#E.2)
+ [*E.3* Einstellungen](#E.3)
+ [*E.4* Rückgängig und Wiederherstellen](#E.4)


## <a name="E.1"></a> *E.1* Projekt

Im Schnittprogramm speichert Vitascene seine Einstellungen im Clip. Ein eigenes Projekt brauchen Sie nur, wenn Sie einen Effekt aufheben oder weitergeben möchten. Die Befehle finden Sie im Menü **Datei** und in der Symbolleiste:

| Befehl | Wirkung |
|---|---|
| **neues Projekt** | Mit einem leeren Effekt beginnen |
| **Öffnen ...** | Ein gespeichertes Vitascene-Projekt laden |
| **Sichern** / **Sichern als ...** | Das Projekt speichern |
| **Projekt anhängen ...** | Ein anderes Projekt zeitlich hinten anfügen |
| **zurück zum Schnittprogramm** | Speichern und zum Schnittprogramm zurückkehren (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* Exportieren

Unter **Exportieren** geben Sie den Effekt als **Animation** (Videodatei) oder als **Einzelbilder** (Bildsequenz) aus. Das ist nützlich, um einen Effekt außerhalb des Schnittprogramms zu verwenden, z. B. als Hintergrund. Im normalen Plugin-Betrieb rendert das Schnittprogramm, ein Export ist dann nicht nötig.


## <a name="E.3"></a> *E.3* Einstellungen

### <a name="E.3.1"></a> *E.3.1* Suchpfade für Grafiken und Animationen

Projekte enthalten verwendete Grafiken und Animationen nicht selbst, sondern nur deren Pfad. Öffnen Sie ein Projekt auf einem anderen Rechner, sucht Vitascene fehlende Dateien in den hier eingetragenen Ordnern. Mit **Neu** fügen Sie einen Ordner hinzu, mit **Entfernen** löschen Sie ihn.

> :exclamation: Unterordner werden nicht durchsucht.


## <a name="E.4"></a> *E.4* Rückgängig und Wiederherstellen

<kbd>Strg</kbd>+<kbd>Z</kbd> macht den letzten Schritt rückgängig, **Wiederherstellen** im Menü **Bearbeiten** holt ihn zurück.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Vitascene im Schnittprogramm

Vitascene arbeitet in allen Schnittprogrammen gleich:

1. Den Vitascene-**Filter** auf einen Clip legen bzw. den Vitascene-**Übergang** zwischen zwei Clips.
2. Vitascene über die Effekteinstellungen öffnen.
3. Vorlage wählen und anpassen.
4. Mit <kbd>F12</kbd> zurückkehren. Die Einstellungen bleiben im Clip gespeichert.

Wo Sie die Einträge finden, zeigen die folgenden Abschnitte.

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Vorlagen im Effektfenster](#F.1.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X und Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* Grafikkarte](#F.8)

> :bulb: Welche Versionen der Schnittprogramme unterstützt werden, steht auf der Übersicht [Plugins je Schnittprogramm](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

Der Ablauf ist in allen Schnittprogrammen gleich. Nur die Namen der Fenster und Menüs unterscheiden sich; sie stehen in der Tabelle des jeweiligen Programms.

**Als Filter**

![](./m/f-filter.png "Vitascene als Filter")

1. Im Effektfenster des Schnittprogramms die Gruppe öffnen (**Ort** in der Tabelle).
2. **Vitascene** auf den Clip ziehen (**Einfügen**).
3. In den Effekteinstellungen das Vitascene-Fenster öffnen (**Öffnen**).

**Als Übergang**

![](./m/f-transition.png "Vitascene als Übergang")

1. Im Effektfenster die Gruppe der Übergänge öffnen.
2. **Vitascene** zwischen zwei Clips ziehen.
3. In den Einstellungen des Übergangs das Vitascene-Fenster öffnen.

> :exclamation: In DaVinci Resolve wählen Sie in Schritt 2 den Effekt **Vitascene v6** unter **Open FX** › **proDAD** (siehe [*F.4*](#F.4)). In Wondershare Filmora entfällt Schritt 3, dort ist jede Vorlage ein eigener Effekt (siehe [*F.6*](#F.6)).

<!-- TODO: Anzeigenamen der Einträge in jedem Host mit 6.0 prüfen. -->


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

Produktinfos: [proDAD für Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Vorlagen im Effektfenster

In Premiere Pro finden Sie alle Vitascene-Vorlagen direkt im Fenster **Effekte** unter **Vorgaben** › **Vitascene**, jede mit Vorschaubild. So sehen Sie gleich, wie eine Vorlage wirkt, und legen sie mit einem Zug auf den Clip. Das Vitascene-Fenster brauchen Sie dafür nicht.

**Filter-Vorlagen**

![](./m/f-premiere-presets-filter.png "Filter-Vorlagen in Premiere Pro")

1. Im Fenster **Effekte** den Ordner **Vorgaben** › **Vitascene** öffnen.
2. Unter **Filter** eine Gruppe öffnen, z. B. **Film Look**.
3. Die Vorlage auf den Clip ziehen.

<div style="page-break-after: always;"></div>

**Übergangs-Vorlagen**

![](./m/f-premiere-presets-transition.png "Übergangs-Vorlagen in Premiere Pro")

1. Im Fenster **Effekte** den Ordner **Vorgaben** › **Vitascene** öffnen.
2. Unter **Übergänge** eine Gruppe öffnen, z. B. **Glow Wipes**.
3. Die Vorlage auf den Schnitt zwischen zwei Clips ziehen.

Die Ordner entsprechen den Gruppen im Vitascene-Fenster. Eine Filter-Vorlage legt den Effekt **Vitascene** an, eine Übergangs-Vorlage den Übergang **Vitascene Transition**. Beim Übergang wechseln Sie Gruppe und Vorlage auch direkt in den **Effekteinstellungen**. Öffnen Sie danach das Vitascene-Fenster (siehe [*F.1.2*](#F.1.2)), ist die gewählte Vorlage dort schon markiert und Sie passen sie an.

> :bulb: Über das Suchfeld oben im Fenster **Effekte** finden Sie eine Vorlage auch nach ihrem Namen, z. B. „Glow Wipe“.

<!-- TODO: Beschriftung der Schaltfläche zum Öffnen beim Übergang "Vitascene Transition" mit dem Setup prüfen. -->

### <a name="F.1.2"></a> *F.1.2* Vitascene-Effekt einfügen und öffnen

| | Filter | Übergang |
|---|---|---|
| Ort | **Effekte** › **Videoeffekte** › **proDAD** | **Effekte** › **Videoüberblendungen** › **proDAD** |
| Einfügen | Auf den Clip ziehen | Zwischen zwei Clips ziehen |
| Öffnen | **Effekteinstellungen** › Vitascene › **Einrichten** | Übergang anklicken › **Effekteinstellungen** › **Benutzerdefiniert** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

Produktinfos: [proDAD für EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | Filter | Übergang |
|---|---|---|
| Ort | **Effekt** › **Videofilter** › **proDAD** | **Effekt** › **Übergänge** › **proDAD** |
| Einfügen | Auf den Clip ziehen | Zwischen zwei Clips ziehen |
| Öffnen | Doppelklick auf den Eintrag in der **Informationspalette** | Doppelklick auf den Eintrag in der **Informationspalette** |


Jede Änderung in Vitascene sehen Sie sofort auch in der Vorschau von EDIUS.


## <a name="F.3"></a> *F.3* MAGIX Video Pro X und Video deluxe

Produktinfos: [proDAD für MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | Filter | Übergang |
|---|---|---|
| Ort | **Effekte** › **proDAD** | **Blenden** › **Zusatz-Blenden** |
| Einfügen | Clip markieren, dann **Vitascene** anklicken | In den Übergang zweier überlappender Clips ziehen |
| Öffnen | startet direkt | Rechtsklick auf den Übergang › **Einstellungen** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

Produktinfos: [proDAD für DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

In Resolve heißt der Effekt von Vitascene **Vitascene v6**. Er ist ein Platzhalter: Über die Schaltfläche **Edit...** öffnen Sie das Vitascene-Fenster, wählen dort die Vorlage und passen sie an.

| | Filter | Übergang |
|---|---|---|
| Ort | Seite **Edit** › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | Seite **Edit** › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| Einfügen | Auf den Clip ziehen | Auf den Schnitt zwischen zwei Clips ziehen (Clips vorher trimmen, damit Material für den Übergang da ist) |
| Öffnen | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | Übergang anklicken › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

Bis Sie eine Vorlage wählen, zeigt Resolve ein Schachbrettmuster. Zurück zu Resolve geht es mit <kbd>F12</kbd> oder indem Sie das Vitascene-Fenster schließen und die Frage mit **Ja** beantworten.

<!-- TODO: Vitascene v6 ist nur mit Voll-Lizenz aktiv (Holger: so lassen). Hinweis für Nutzer nötig? -->

> :bulb: **Vitascene OFX ist ein eigenes Produkt.** Haben Sie es zusätzlich installiert, sehen Sie in **Open FX** 51 weitere Gruppen, deren Name mit „Vitascene“ beginnt, etwa **Vitascene Film Look FX / Film Look**. Darin ist jede Vorlage ein fertiger Effekt mit dem Zusatz „-- Vitascene“, ohne Vitascene-Fenster und ohne **Edit...**. Diese Effekte gehören nicht zu Vitascene Full oder LE (siehe [Vitascene und Vitascene OFX](#vitascene-ofx)).
>
> Das anpassbare Vitascene finden Sie immer unter **Open FX** › **proDAD** › **Vitascene v6**. Produktseiten: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html), [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html), [proDAD für DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

Produktinfos: [proDAD für VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | Filter | Übergang |
|---|---|---|
| Ort | **Video-FX** › **Vitascene FX** | **Übergänge** › **Vitascene FX** |
| Einfügen | Auf den Clip ziehen | Zwischen zwei überlappende Clips ziehen |
| Vorlage wählen | Im Fenster **Video-Event-FX** aus der Liste der Voreinstellungen | Im Fenster des Übergangs aus der Liste der Voreinstellungen |


Je Gruppe gibt es einen Eintrag, z. B. **Vitascene Film Look**. Die einzelnen Vorlagen der Gruppe wählen Sie in VEGAS als Voreinstellung.

<!-- TODO: Ablauf in VEGAS 23 mit 6.0 prüfen (Voreinstellungsliste, Öffnen des Vitascene-Fensters). -->


## <a name="F.6"></a> *F.6* Wondershare Filmora

Jede Vorlage erscheint als eigener Effekt, geordnet nach Effektpaket und Gruppe. Auch hier wenden Sie die Vorlagen so an, wie sie sind; das Vitascene-Fenster öffnet sich nicht.

| | Filter | Übergang |
|---|---|---|
| Ort | **Effekte** › **Vitascene …** | **Übergänge** › **Vitascene …** |
| Einfügen | Auf den Clip ziehen | Zwischen zwei Clips ziehen |


> :exclamation: Für die schnelle Berechnung auf der Grafikkarte muss in Filmora **GPU verwenden** eingeschaltet sein.

<!-- TODO: Menüpfade in Filmora prüfen; bisher nur im Testhost geprüft. -->


## <a name="F.7"></a> *F.7* Pinnacle Studio

Produktinfos: [proDAD für Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | Filter | Übergang |
|---|---|---|
| Ort | **Effekte** › **proDAD** › **Vitascene** | **Überblendungen** › **proDAD** › **Vitascene** |
| Einfügen | Auf den Clip ziehen | An das Ende eines Clips ziehen |
| Öffnen | Doppelklick auf die magentafarbene Linie im Clip › **Bearbeiten** | Rechtsklick auf die Überblendung › **Überblendeffekte** › **Bearbeiten** › **Bearbeiten** |


Bestätigen Sie nach der Rückkehr aus Vitascene den Dialog von Studio mit **OK**.


## <a name="F.8"></a> *F.8* Grafikkarte

Vitascene rechnet immer auf der Grafikkarte. Ob die Bilder zusätzlich direkt auf der Grafikkarte mit dem Schnittprogramm ausgetauscht werden, hängt vom Programm und dessen Einstellungen ab:

| Schnittprogramm | Schneller Weg |
|---|---|
| Adobe Premiere Pro | Wiedergabe-Engine **Mercury Playback Engine GPU-Beschleunigung (CUDA)** |
| DaVinci Resolve | GPU-Verarbeitung **CUDA** oder **OpenCL** |
| MAGIX | automatisch |
| Wondershare Filmora | **GPU verwenden** einschalten |
| VEGAS Pro, EDIUS, Pinnacle Studio | Austausch über den Hauptspeicher |

<!-- TODO: Direktwege bisher nur auf NVIDIA geprüft; Hinweis für AMD/Intel ergänzen, wenn bekannt. -->


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Hilfe, Info, Updates

Im Menü **Hilfe** finden Sie:

| Befehl | Wirkung |
|---|---|
| **Anleitung ...** | Diese Anleitung öffnen (<kbd>F1</kbd>) |
| **Über Vitascene ...** | Version und Lizenz anzeigen |
| **Aktivieren...** / **Lizenzdatei laden ...** | Vitascene freischalten |
| **Service Update ...** | Nach einer neueren Version suchen |
| **Bei Problem Email schreiben ...** | Eine Supportanfrage vorbereiten |
| **Vitascene Homepage öffnen ...** | Tipps, FAQ und Neuigkeiten |

Im Internet:

- Häufige Fragen: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Anleitungen und Tutorials: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Support kontaktieren: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* Tastenkürzel

| Tasten | Wirkung | Siehe auch |
|:---|:---|:---|
| <kbd>F12</kbd> | Speichern und zum Schnittprogramm zurückkehren | [*F*](#F) |
| <kbd>F1</kbd> | Anleitung öffnen | [*G*](#G) |
| <kbd>Leertaste</kbd> | Wiedergabe starten und stoppen | [*D.1*](#D.1) |
| <kbd>Entf</kbd> | Keyframe am Zeitcursor löschen | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | Vorschau vergrößern / verkleinern | [*C.1*](#C.1) |
| <kbd>Strg</kbd>+<kbd>Z</kbd> | Rückgängig | [*E.4*](#E.4) |
| <kbd>Strg</kbd>+<kbd>S</kbd> | Projekt sichern | [*E.1*](#E.1) |
| <kbd>Strg</kbd>+<kbd>O</kbd> | Projekt öffnen | [*E.1*](#E.1) |
| <kbd>Strg</kbd>+<kbd>Q</kbd> | Beenden | |

<!-- TODO: Tastenkürzel mit 6.0 prüfen (Leertaste, Strg+O). -->


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* Übersicht der Effektpakete

Vitascene 6 enthält 1.972 Vorlagen: 294 Filter und 1.678 Übergänge in 20 Effektpaketen.

### Filter

| Paket | Vorlagen | Inhalt |
|---|---:|---|
| Film Look FX | 63 | Kino-Looks, extreme Looks und alter Film |
| Art Look FX | 43 | Getönte Film-Looks, Kunst- und Kontrast-Looks |
| Defocus/Blur FX | 15 | Unschärfe und Bokeh |
| Photo Frame FX | 36 | Fotorahmen, Masken und Bild im Bild |
| Lights/Reflections FX | 44 | Lichtstrahlen, Funkeln, Sternfunkeln, Spotlicht |
| Text/Logo FX | 74 | Strahlen, Licht, Schatten, Aura und Abflachung für Texte und Logos |
| View FX | 19 | Glas, Schmutz und Tilt-Shift |

### Übergänge

| Paket | Vorlagen | Inhalt |
|---|---:|---|
| Text | 48 | Übergänge mit Textwirkung |
| Only IN/OUT | 172 | Effekte nur zum Ein- oder Ausblenden |
| Defocus and Blur | 25 | Weiche Übergänge mit Unschärfe und Bokeh |
| Glitch | 316 | Digitale Störungen |
| Seamless | 671 | Nahtlose Übergänge mit Bewegung |
| Spectral | 153 | Farbspektren und Lichtbrechung |
| Ripples | 43 | Wellen und Kreise |
| Lights and Reflections | 68 | Glitzer, Funkeln, Licht und Lichtstrahlen |
| Glow | 37 | Leuchtende Wischblenden |
| Fire and Ice | 33 | Durchbrennen, Frost, Regenbogen |
| Misc | 31 | Formen, Radial und Sonstiges |
| Classics | 24 | Klassische Blenden |
| Stripe | 57 | Streifen, Ziegel, Echo, Fächer, Blätter, Spuren |

<!-- TODO: Prüfen, ob die Effektpakete einzeln erhältlich sind und in allen Hosts gleich heißen. -->
