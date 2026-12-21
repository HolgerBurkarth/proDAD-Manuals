<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (it). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/it.json).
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

![](./m/splash.png "Schermata iniziale di proDAD Vitascene 6")

Vitascene è un software per effetti di luce ed effetti video. Funziona come programma autonomo e come plugin in molti programmi di montaggio, ad esempio Adobe Premiere Pro, DaVinci Resolve, EDIUS, MAGIX e VEGAS Pro. Si applica Vitascene come **filtro** a una clip oppure come **transizione** tra due clip.

Sono disponibili quasi 2.000 preset pronti: look cinematografici, sfocatura e bokeh, raggi di luce e riflessi, effetti per testi e grafiche con canale alfa e centinaia di transizioni, da tendine, zoom e distorsioni fino a oltre 300 effetti glitch. Luminosità, contrasto e colore si possono regolare e controllare nel tempo con i fotogrammi chiave. Vitascene calcola sulla scheda grafica e mostra l'anteprima in tempo reale, anche ad alte risoluzioni fino a 8K.

Il funzionamento è semplice: scegliere un preset, regolarlo se serve, fatto.

Pagina del prodotto: [https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Sostituire il link con la pagina di Vitascene 6 appena esiste. Introduzione basata sulla pagina V5 PRO (stato 18/12/2026). -->

---

**Sviluppatore del software:** Holger Burkarth<br>
**Autore del manuale:** Holger Burkarth. Questa documentazione è stata scritta con l'aiuto dell'IA.<br>
**Holger Burkarth in rete:** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: Aggiungere il link LinkedIn di Holger. -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> Indice

+ [*p.2* Informazioni su proDAD](#prodad)
+ [*p.3* Contatti e note legali](#contact)
+ [*p.4* Novità di Vitascene 6](#new-features)
+ [*p.5* Requisiti di sistema](#system-requirements)
+ [*p.6* Installazione](#installation)
+ [*p.7* Attivazione e licenze](#activation)
+ [*p.8* Interfaccia principale](#MainUI)
+ [*W* Workshop](#workshops)
+ [*A* Navigazione](#A)
+ [*B* Regolare l'effetto](#B)
+ [*C* Anteprima](#C)
+ [*D* Timeline e fotogrammi chiave](#D)
+ [*E* Progetto e impostazioni](#E)
+ [*F* Vitascene nel programma di montaggio](#F)
+ [*G* Aiuto, informazioni, aggiornamenti](#G)
+ [*X.1* Scorciatoie da tastiera](#short-cuts)
+ [*X.2* Pacchetti di effetti](#effect-packs)


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> Informazioni su proDAD

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD è un'azienda tedesca specializzata nello sviluppo e nella distribuzione di software di alta qualità per il montaggio video e l'elaborazione delle immagini. Dalla sua fondazione nel 1990, proDAD si è affermata come fornitore di soluzioni innovative per il montaggio video.

proDAD unisce l'esperienza nella tecnologia digitale di immagini e video al proprio sviluppo software. I prodotti offrono strumenti per ottimizzare, modificare e creare video e immagini: effetti, filtri, stabilizzazione e altro ancora. Si distinguono per un uso semplice, prestazioni elevate e una qualità eccellente, e sono adatti sia ai principianti sia ai professionisti.

Uno dei punti di forza è la stabilizzazione video. proDAD ha sviluppato diversi procedimenti brevettati che riducono efficacemente il tremolio e garantiscono un'immagine stabile e professionale. Molti professionisti del cinema, della televisione e dello sport utilizzano questa tecnologia.

proDAD collabora strettamente con i principali produttori di programmi di montaggio. I prodotti sono disponibili come programmi autonomi, ma si integrano perfettamente anche come plugin nei programmi di montaggio esistenti. Montatori video, filmmaker, YouTuber e altri creativi in tutto il mondo li usano per realizzare video straordinari.


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> Contatti e note legali

### Contatti

Noi di proDAD rispondiamo volentieri a tutte le domande sul nostro programma.

- **E-mail:** [support@prodad.com](mailto:support@prodad.com)
- **Telefono:** +49 (0)7462 9459 0
- **Indirizzo postale:** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Germania
- **Sito web:** [www.proDAD.com](https://www.prodad.com)
- **Modulo di contatto:** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> Licenza e copyright

**Vitascene** è un prodotto software proprietario sviluppato e distribuito da proDAD GmbH. Copyright © 2027 proDAD GmbH. Tutti i diritti riservati. L'uso del software è soggetto alle condizioni di licenza di proDAD GmbH. Tutti i prodotti e i marchi citati sono marchi dei rispettivi proprietari.

### Contratto di licenza

- **Installazione:** installando il software accetti le condizioni di copyright, il contratto di licenza e la procedura di licenza.
- **Uso:** proDAD GmbH ti concede il diritto di usare questo prodotto per lo scopo previsto su un computer.
- **Responsabilità:** la responsabilità per qualsiasi pretesa è limitata alla sostituzione o al prezzo d'acquisto del prodotto. proDAD GmbH e i suoi licenzianti non rispondono di danni derivanti dall'impossibilità di usare questo prodotto.
- **Documentazione:** il manuale è stato redatto con la massima cura; proDAD non si assume tuttavia alcuna responsabilità per le conseguenze di indicazioni o informazioni errate. Con riserva di modifiche tecniche ed estetiche.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Germania * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Novità di Vitascene 6

Rispetto a Vitascene 5, la maggior parte delle novità riguarda il motore interno:

- **Più veloce grazie alla scheda grafica:** Vitascene ora calcola con Direct3D 11. Dove il programma di montaggio lo consente, Vitascene scambia le immagini direttamente sulla scheda grafica (ad es. CUDA in Adobe Premiere Pro, OpenCL o CUDA in DaVinci Resolve). Anteprima ed esportazione diventano molto più veloci.
- **Maggiore profondità di colore:** in Premiere Pro, DaVinci Resolve e VEGAS Pro, Vitascene elabora le immagini anche in virgola mobile a 32 bit.
- **Nuovi programmi di montaggio:** Vitascene funziona ora anche in Wondershare Filmora e nelle versioni attuali dei programmi di montaggio più diffusi (vedi [*F* Vitascene nel programma di montaggio](#F)).
- **Preset direttamente in Premiere Pro:** tutti i 1.972 preset sono disponibili nel pannello Effetti di Premiere Pro in **Predefiniti** › **Vitascene**, ognuno con un'immagine di anteprima (vedi [*F.1.1*](#F.1.1)).
- **Interfaccia rinnovata:** design scuro e più tranquillo, nuove icone e una ricerca nei preset.

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.5* <a name="system-requirements"></a> Requisiti di sistema

- Windows 10 o 11, 64 bit
- Scheda grafica con Direct3D 11
- Uno dei programmi di montaggio supportati (vedi [*F*](#F))

Informazioni aggiornate sulla pagina del prodotto: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

## *p.6* <a name="installation"></a> Installazione

Il setup installa Vitascene e configura i plugin per tutti i programmi di montaggio trovati. Riavvia poi il programma di montaggio, così che trovi gli effetti Vitascene.

- Versione demo: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Aggiornamento da una versione precedente: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> Attivazione e licenze

### <a name="activation-steps"></a> Attivare Vitascene

Dopo l'acquisto ricevi un codice di attivazione (numero di serie), via e-mail in caso di consegna elettronica. Per sbloccare Vitascene:

> 1. Avvia Vitascene, come programma autonomo o come plugin dal programma di montaggio.

> 2. Nel menu **Aiuto** scegli **Attiva...**.

![Menu Aiuto con il comando Attiva](./m/activate-menu.png)

> 3. Inserisci il codice di attivazione e fai clic su **Attiva**.

> :exclamation: Per l'attivazione il computer deve essere connesso a Internet. Se non riesce, controlla il codice e le impostazioni di sicurezza (ad es. firewall) e riprova.

Un codice di attivazione vale per il programma autonomo e per tutti i plugin. È attivo su un computer. Per trasferire Vitascene su un altro computer, reimposta l'attivazione nel tuo account cliente (vedi sotto) e attiva Vitascene sul nuovo computer con lo stesso codice.

### <a name="account"></a> Account cliente su prodad.com

Crea un account cliente su [www.prodad.com](https://www.prodad.com) con lo stesso indirizzo e-mail usato per l'acquisto. Conferma l'account tramite il link nell'e-mail di conferma. In alto a destra, sotto **Il mio account** › **I miei acquisti**, trovi poi:

- tutti i prodotti acquistati con i relativi codici di attivazione,
- accanto a ogni codice il pulsante **Reimposta attivazione**. Il codice torna così libero, ad esempio per un computer nuovo o reinstallato.

- Creare e confermare un account: [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- Reimpostare da soli l'attivazione: [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- Codice perso: [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

Se hai ricevuto un file di licenza dal supporto, caricalo con **Aiuto** › **Carica file di licenza ...**.

<!-- TODO: Verificare la finestra di attivazione della 6.0. -->

### <a name="demo-mode"></a> Riconoscere la versione demo

Senza attivazione Vitascene funziona come versione demo. Puoi provare tutti gli effetti, ma il risultato nel programma di montaggio porta una filigrana. Riconosci la versione demo da:

- **Barra del titolo:** dopo il nome del programma compare **[non registrato]**.
- **Finestra informazioni:** in **Aiuto** › **A proposito di Vitascene ...** compare **Il programma non è ancora registrato !** invece del tuo nome come licenziatario.
- **Filigrana** nell'anteprima e nel video esportato.

Dopo l'attivazione queste indicazioni scompaiono.

### <a name="licenses"></a> Licenze: Full e LE

| | Full | LE |
|---|---|---|
| Preset | tutti i 1.972 (294 filtri, 1.678 transizioni) | una selezione (Vitascene 5: oltre 320) |
| Programma autonomo e plugin | sì | sì |
| DaVinci Resolve: Vitascene con finestra propria, preset regolabili | sì | no |

Prezzi e contenuto esatto sono sulla [pagina del prodotto](https://www.prodad.com/VitaScene-V5-PRO-103685.html). Le licenze e i codici acquistati li trovi nel tuo [account cliente](#account).

### <a name="vitascene-ofx"></a> Vitascene e Vitascene OFX

Oltre a Vitascene (Full e LE) esiste il prodotto separato **Vitascene OFX** per DaVinci Resolve e VEGAS Pro. Si acquista e si installa a parte.

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| Che cosa ottieni | un effetto che apre la finestra Vitascene; lì scegli e regoli il preset | ogni preset come effetto pronto nel programma di montaggio (51 gruppi in Resolve) |
| Regolazione | preset liberamente regolabile, con fotogrammi chiave | solo le impostazioni del programma di montaggio, nessuna finestra Vitascene |
| Programma autonomo | sì | no |
| Programmi di montaggio | tutti quelli del capitolo [*F*](#F) | DaVinci Resolve, VEGAS Pro |
| Pagina del prodotto | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

Questo manuale descrive Vitascene. Gli effetti pronti di Vitascene OFX (detti anche «Instant-FX») non ne fanno parte.


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> Interfaccia principale

Vitascene si apre dal programma di montaggio in una finestra propria. La versione stand-alone ha la stessa interfaccia.

![Finestra principale](./m/mainui.png "Finestra principale di Vitascene 6 con le aree da A a G")

+ [*A* Navigazione](#A): scegliere aree e pagine di Vitascene
+ [*B* Regolare l'effetto](#B): scegliere i preset e impostare i cursori
+ [*C* Anteprima](#C): vedere il risultato
+ [*D* Timeline e fotogrammi chiave](#D): riprodurre, scegliere un istante, modifiche nel tempo
+ [*E* Progetto e impostazioni](#E): barra dei menu e barra degli strumenti
+ [*F* Vitascene nel programma di montaggio](#F): inserire l'effetto e tornare indietro
+ [*G* Aiuto, informazioni, aggiornamenti](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Workshop

+ [*W.1* Avvio rapido](#workshop-quick-start)
+ [*W.2* Animare un filtro con i fotogrammi chiave](#workshop-keyframes)
+ [*W.3* Regolare una transizione](#workshop-transition)
+ [*W.4* Salvare un preset personale](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* Avvio rapido

Ecco come applicare un filtro Vitascene a una clip. L'esempio usa Adobe Premiere Pro; negli altri programmi di montaggio le voci si trovano dove indicato nel capitolo [*F*](#F).

> :exclamation: I workshop usano la finestra di Vitascene. In DaVinci Resolve usa a questo scopo l'effetto **Vitascene v6** (vedi [*F.4*](#F.4)). In Wondershare Filmora scegli i preset direttamente nel programma di montaggio e non li regoli ulteriormente (vedi [*F.6*](#F.6)).

> :bulb: In Premiere Pro è ancora più rapido: trascina un preset direttamente da **Predefiniti** › **Vitascene** sulla clip (vedi [*F.1.1*](#F.1.1)).

> 1. Trascina l'effetto **Vitascene** dagli effetti video (cartella **proDAD**) su una clip nella timeline.

> 2. Apri Vitascene con il pulsante nei controlli effetti della clip.

> 3. In alto nell'elenco dei preset scegli un gruppo, ad es. **Film Look**. Un clic su una miniatura mostra subito l'effetto nell'[*C* Anteprima](#C).

![](./m/workshop-quickstart-2.png "Scegliere un preset")

> :bulb: Con il campo di ricerca sopra i preset trovi gli effetti per nome, ad es. "Heart".

> 4. Se serve, regola l'effetto, ad es. luminosità o intensità (vedi [*B* Regolare l'effetto](#B)).

> 5. Torna indietro con <kbd>F12</kbd> o con il pulsante **Torna al programma di montaggio video**. Vitascene salva automaticamente le impostazioni nella clip.

![](./m/workshop-quickstart-3.png "Tornare al programma di montaggio")

Per modificare l'effetto in seguito, riapri Vitascene dai controlli effetti della clip.


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* Animare un filtro con i fotogrammi chiave

Un effetto non deve restare uguale per tutta la sua durata. Con i fotogrammi chiave puoi ad es. farlo comparire lentamente. Esempio: raggi di luce (**Rays**) che si intensificano dietro un titolo.

> 1. Applica Vitascene alla clip e scegli un preset del gruppo **Text/Logo + Rays** (vedi [*W.1*](#workshop-quick-start)).

> 2. Attiva **Fotogrammi chiave** sotto la timeline.

![](./m/workshop-keyframes-1.png "Attivare i fotogrammi chiave")

> 3. Porta il cursore temporale all'inizio. Trascina il cursore dell'intensità dei raggi su un valore basso. Vitascene crea automaticamente un fotogramma chiave in quel punto.

> 4. Porta il cursore temporale circa a metà e trascina lo stesso cursore su un valore alto. Si crea un secondo fotogramma chiave.

![](./m/workshop-keyframes-2.png "Due fotogrammi chiave nella timeline")

> 5. Riproduci l'effetto (<kbd>Spazio</kbd> o pulsante di riproduzione). I raggi si intensificano in modo continuo tra i due fotogrammi chiave.

> 6. Torna al programma di montaggio con <kbd>F12</kbd>.

> :bulb: Per eliminare un fotogramma chiave, porta il cursore temporale su di esso e premi <kbd>Canc</kbd>. Maggiori dettagli in [*D.3*](#D.3).


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* Regolare una transizione

> 1. Trascina **Vitascene** dalle transizioni del programma di montaggio tra due clip (vedi [*F*](#F)).

> 2. Apri Vitascene dalle impostazioni della transizione.

> 3. Scegli un gruppo in **Transition Group**, ad es. **Shape Wipes**, e fai clic su un preset.

![](./m/workshop-transition-1.png "Scegliere un preset di transizione")

> 4. Riproduci la transizione nell'anteprima. Nella timeline vedi come la clip A passa alla clip B.

> 5. Modifica ad es. il colore della luce o la morbidezza del bordo con i cursori (vedi [*B*](#B)).

> 6. Torna al programma di montaggio con <kbd>F12</kbd>.

> :exclamation: La durata della transizione è stabilita dal programma di montaggio. Modificala lì, non in Vitascene.


## <a name="workshop-own-preset"></a> *W.4* Salvare un preset personale

Quando un effetto è regolato a tuo piacimento, salvalo come preset personale e riutilizzalo in altre clip.

> 1. Completa la regolazione dell'effetto.

> 2. Salvalo nell'elenco dei preset come nuovo preset e assegnagli un nome.

> 3. In un'altra clip trovi il preset nello stesso elenco e lo applichi con un clic.


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Navigazione

![](./m/ui-a.png "Navigazione")

A sinistra nella finestra scegli su cosa stai lavorando. La navigazione mostra Vitascene a scelta come:

- **Struttura:** le pagine nell'ordine di lavoro abituale.
- **Vista ad albero:** tutti gli elementi dell'effetto corrente come albero.

Si passa dall'una all'altra in basso nella navigazione.

+ [*A.1* Aree](#A.1)
+ [*A.2* Indietro e avanti](#A.2)


## <a name="A.1"></a> *A.1* Aree

| Area | A cosa serve |
|---|---|
| **Modelli - Filtri** | Scegliere i preset (in una transizione, i preset di transizione) |
| **Video A** / **Video B** | Sorgente dell'effetto; nel programma di montaggio, il video della clip |
| **Filtro** | I cursori dell'effetto vero e proprio, vedi [*B*](#B) |
| **Correzione colore** | Luminosità, contrasto, saturazione, tonalità, gamma |
| **Anteprima** | Creare un'anteprima calcolata, vedi [*C.3*](#C.3) |
| **Esporta** | Esportare un'animazione o singoli fotogrammi, vedi [*E.2*](#E.2) |
| **Impostazioni** | Vedi [*E.3*](#E.3) |
| **Progetti recenti** | Aprire un progetto precedente |


## <a name="A.2"></a> *A.2* Indietro e avanti

Come in un browser web, con **Indietro** e **Avanti** passi tra le ultime pagine visitate. Entrambi i comandi si trovano nel menu **Strumenti**.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Regolare l'effetto

![](./m/ui-b.png "Preset e cursori")

In alto vedi i preset, sotto i cursori dell'effetto scelto. Ogni preset è un effetto completo; i cursori lo modificano.

+ [*B.1* Scegliere un preset](#B.1)
+ [*B.2* Usare i cursori](#B.2)
+ [*B.3* Sorgente: Video A e Video B](#B.3)
+ [*B.4* Correzione colore](#B.4)
+ [*B.5* Sospendere l'effetto](#B.5)


## <a name="B.1"></a> *B.1* Scegliere un preset

- Con l'elenco in alto scegli un gruppo, ad es. **Film Look** o **Sparkle**. La freccia accanto porta al gruppo superiore.
- Un clic su una miniatura applica il preset. Il preset scelto ha una cornice colorata.
- Il campo di ricerca trova i preset per nome.
- Con il pulsante in alto a destra scegli la visualizzazione dell'elenco (icone grandi o piccole, elenco).

> :bulb: Sotto i preset c'è un cursore **Specializzazione**. Raccoglie i cursori più importanti del preset scelto, senza dover cambiare pagina.


## <a name="B.2"></a> *B.2* Usare i cursori

![](./m/slider.png "Cursore con campi per minimo, valore iniziale e massimo")

Accanto al cursore, ogni controllo ha tre pulsanti e un campo numerico:

- **Trascinare il cursore:** modificare il valore in modo approssimativo.
- **Pulsante sinistro e destro:** passa al valore usuale più piccolo o più grande.
- **Pulsante centrale (ad es. "0 %" o "Neutrale"):** riporta il cursore al valore iniziale.
- **Campo numerico:** digitare il valore esatto; le piccole frecce accanto lo modificano a passi.

Se **Fotogrammi chiave** è attivo, ogni modifica crea un fotogramma chiave nell'istante corrente (vedi [*D.3*](#D.3)).


## <a name="B.3"></a> *B.3* Sorgente: Video A e Video B

Nel programma di montaggio, **Video A** è la clip su cui si trova il filtro. In una transizione, **Video A** è la prima e **Video B** la seconda clip. Di norma qui non serve impostare nulla.

In **Tipo di riempimento** puoi usare al posto del video anche un colore unico (**Colore singolo**) o un'**Grafica / Animazione**, ad es. per applicare un effetto a un logo.


## <a name="B.4"></a> *B.4* Correzione colore

Con **Luminosità**, **Contrasto**, **Saturazione**, **Tonalità colore** e **Gamma** adatti il risultato al tuo video. Il pulsante centrale **Neutrale** azzera ogni valore.


## <a name="B.5"></a> *B.5* Sospendere l'effetto

Tieni premuto il pulsante **Sospendi effetto** sopra l'anteprima per vedere il video senza effetto. Così confronti rapidamente prima e dopo.


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Anteprima

![](./m/ui-c.png "Anteprima")

L'anteprima mostra il risultato nell'istante corrente. Sopra compaiono la posizione temporale e il nome del preset scelto.

+ [*C.1* Dimensione di visualizzazione](#C.1)
+ [*C.2* Qualità di visualizzazione](#C.2)
+ [*C.3* Anteprima calcolata](#C.3)


## <a name="C.1"></a> *C.1* Dimensione di visualizzazione

Il campo con la percentuale nella barra degli strumenti (ad es. **50%**) stabilisce la dimensione dell'immagine visualizzata. In alternativa modifichi la dimensione con <kbd>+</kbd> e <kbd>-</kbd>.


## <a name="C.2"></a> *C.2* Qualità di visualizzazione

Nel menu **Visualizza** scegli tra **Bassa - Veloce**, **Media**, **Buona** e **Alta qualità - Risultato finale**. Una qualità inferiore rende l'anteprima più fluida; non influisce sul risultato nel programma di montaggio.


## <a name="C.3"></a> *C.3* Anteprima calcolata

Se un effetto è troppo complesso per essere riprodotto fluidamente, calcola un'animazione di anteprima con **Anteprima** nella navigazione. Viene poi riprodotta a piena velocità.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Timeline e fotogrammi chiave

![](./m/ui-d.png "Riproduzione e timeline")

+ [*D.1* Riproduzione](#D.1)
+ [*D.2* Timeline](#D.2)
+ [*D.3* Fotogrammi chiave](#D.3)


## <a name="D.1"></a> *D.1* Riproduzione

Il pulsante centrale avvia e ferma la riproduzione, i due esterni saltano all'inizio o alla fine. La riga sottostante mostra la posizione corrente, il frame rate raggiunto e l'intervallo riprodotto, ad es. "Play: 1,43 (46 fps) da 0,0 a 2,0".


## <a name="D.2"></a> *D.2* Timeline

La timeline rappresenta la durata dell'effetto. La linea verticale rossa è il cursore temporale; trascinala per scegliere un istante. I due indicatori alle estremità delimitano l'intervallo riprodotto.

> :exclamation: Nel programma di montaggio la durata è determinata dalla clip o dalla transizione. Non si può modificare in Vitascene.


## <a name="D.3"></a> *D.3* Fotogrammi chiave

Con i fotogrammi chiave modifichi un effetto nel tempo.

- **Attivare:** spunta **Fotogrammi chiave** sotto la timeline.
- **Impostare:** porta il cursore temporale all'istante desiderato, poi modifica un cursore. Il fotogramma chiave appare come rombo nella timeline.
- **Modificare:** porta il cursore temporale sul fotogramma chiave e sposta il cursore.
- **Eliminare:** porta il cursore temporale sul fotogramma chiave e premi <kbd>Canc</kbd>.

Tra due fotogrammi chiave Vitascene calcola da solo i valori, quindi l'effetto cambia in modo uniforme. Se **Fotogrammi chiave** è disattivato, ogni modifica vale per tutta la durata.

Il workshop [*W.2*](#workshop-keyframes) mostra un esempio passo per passo.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Progetto e impostazioni

![](./m/ui-e.png "Barra dei menu e barra degli strumenti")

+ [*E.1* Progetto](#E.1)
+ [*E.2* Esportare](#E.2)
+ [*E.3* Impostazioni](#E.3)
+ [*E.4* Annulla e ripristina](#E.4)


## <a name="E.1"></a> *E.1* Progetto

Nel programma di montaggio Vitascene salva le impostazioni nella clip. Un progetto separato serve solo se vuoi conservare o condividere un effetto. I comandi si trovano nel menu **File** e nella barra degli strumenti:

| Comando | Funzione |
|---|---|
| **Nuovo progetto** | Iniziare con un effetto vuoto |
| **Apri ...** | Caricare un progetto Vitascene salvato |
| **Salva** / **Salva con nome ...** | Salvare il progetto |
| **Aggiungi progetto ...** | Aggiungere un altro progetto alla fine |
| **Torna al programma di montaggio video** | Salvare e tornare al programma di montaggio (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* Esportare

In **Esporta** esporti l'effetto come **Animazione** (file video) o come **Immagini singole** (sequenza di immagini). È utile per usare un effetto al di fuori del programma di montaggio, ad es. come sfondo. Nel normale uso come plugin il rendering lo fa il programma di montaggio, quindi l'esportazione non serve.


## <a name="E.3"></a> *E.3* Impostazioni

### <a name="E.3.1"></a> *E.3.1* Percorsi di ricerca per immagini e animazioni

I progetti non contengono le immagini e le animazioni usate, ma solo il loro percorso. Se apri un progetto su un altro computer, Vitascene cerca i file mancanti nelle cartelle indicate qui. Con **Nuovo** aggiungi una cartella, con **Rimuovi** la elimini.

> :exclamation: Le sottocartelle non vengono analizzate.


## <a name="E.4"></a> *E.4* Annulla e ripristina

<kbd>Ctrl</kbd>+<kbd>Z</kbd> annulla l'ultimo passaggio, **Ripristina** nel menu **Modifica** lo ripristina.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Vitascene nel programma di montaggio

Vitascene funziona allo stesso modo in tutti i programmi di montaggio:

1. Applicare il **filtro** Vitascene a una clip o la **transizione** Vitascene tra due clip.
2. Aprire Vitascene dai controlli effetti.
3. Scegliere un preset e regolarlo.
4. Tornare indietro con <kbd>F12</kbd>. Le impostazioni restano salvate nella clip.

Le sezioni seguenti mostrano dove si trovano le voci.

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Preset nel pannello Effetti](#F.1.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X e Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* Scheda grafica](#F.8)

> :bulb: Le versioni supportate dei programmi di montaggio sono indicate nella panoramica [Plugin per programma di montaggio](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

La procedura è la stessa ovunque. Cambiano solo i nomi delle finestre e dei menu, riportati nella tabella di ciascun programma.

**Come filtro**

![](./m/f-filter.png "Vitascene come filtro")

1. Nella finestra degli effetti del programma di montaggio, aprire il gruppo (**Posizione** nella tabella).
2. Trascinare **Vitascene** sulla clip (**Inserire**).
3. Aprire la finestra di Vitascene nei controlli effetti (**Aprire**).

**Come transizione**

![](./m/f-transition.png "Vitascene come transizione")

1. Nella finestra degli effetti, aprire il gruppo delle transizioni.
2. Trascinare **Vitascene** tra due clip.
3. Aprire la finestra di Vitascene nelle impostazioni della transizione.

> :exclamation: In DaVinci Resolve, al passaggio 2 scegli l'effetto **Vitascene v6** in **Open FX** › **proDAD** (vedi [*F.4*](#F.4)). In Wondershare Filmora il passaggio 3 non c'è; lì ogni preset è un effetto a sé (vedi [*F.6*](#F.6)).

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

Informazioni sul prodotto: [proDAD per Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Preset nel pannello Effetti

In Premiere Pro trovi tutti i preset di Vitascene direttamente nel pannello **Effetti** in **Predefiniti** › **Vitascene**, ognuno con un'immagine di anteprima. Vedi subito l'effetto di un preset e lo applichi alla clip con un solo trascinamento. La finestra di Vitascene non serve.

**Preset di filtro**

![](./m/f-premiere-presets-filter.png "Preset di filtro in Premiere Pro")

1. Nel pannello **Effetti** apri la cartella **Predefiniti** › **Vitascene**.
2. In **Filtri** apri un gruppo, ad es. **Film look**.
3. Trascina il preset sulla clip.

<div style="page-break-after: always;"></div>

**Preset di transizione**

![](./m/f-premiere-presets-transition.png "Preset di transizione in Premiere Pro")

1. Nel pannello **Effetti** apri la cartella **Predefiniti** › **Vitascene**.
2. In **Transizioni** apri un gruppo, ad es. **Glow Wipes**.
3. Trascina il preset sul taglio tra due clip.

Le cartelle corrispondono ai gruppi della finestra di Vitascene. Un preset di filtro aggiunge l'effetto **Vitascene**, un preset di transizione la transizione **Vitascene Transition**. Per una transizione puoi cambiare gruppo e preset anche direttamente negli **Controllo effetti**. Se poi apri la finestra di Vitascene (vedi [*F.1.2*](#F.1.2)), il preset scelto è già selezionato e puoi regolarlo.

> :bulb: Con il campo di ricerca in alto nel pannello **Effetti** trovi un preset anche per nome, ad es. «Glow Wipe».

### <a name="F.1.2"></a> *F.1.2* Inserire e aprire l'effetto Vitascene

| | Filtro | Transizione |
|---|---|---|
| Posizione | **Effetti** › **Effetti video** › **proDAD** | **Effetti** › **Transizioni video** › **proDAD** |
| Inserire | Trascinare sulla clip | Trascinare tra due clip |
| Aprire | **Controllo effetti** › Vitascene › **Imposta** | Fare clic sulla transizione › **Controllo effetti** › **Personalizzato** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

Informazioni sul prodotto: [proDAD per EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | Filtro | Transizione |
|---|---|---|
| Posizione | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| Inserire | Trascinare sulla clip | Trascinare tra due clip |
| Aprire | Doppio clic sulla voce nella **Information palette** | Doppio clic sulla voce nella **Information palette** |


Ogni modifica in Vitascene compare subito anche nell'anteprima di EDIUS.


## <a name="F.3"></a> *F.3* MAGIX Video Pro X e Video deluxe

Informazioni sul prodotto: [proDAD per MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | Filtro | Transizione |
|---|---|---|
| Posizione | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| Inserire | Selezionare la clip, poi fare clic su **Vitascene** | Trascinare nella transizione di due clip sovrapposte |
| Aprire | Si avvia direttamente | Clic destro sulla transizione › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

Informazioni sul prodotto: [proDAD per DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

In Resolve l'effetto di Vitascene si chiama **Vitascene v6**. È un contenitore: il pulsante **Edit...** apre la finestra Vitascene, in cui scegli e regoli il preset.

| | Filtro | Transizione |
|---|---|---|
| Posizione | Pagina **Edit** › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | Pagina **Edit** › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| Inserire | Trascinare sulla clip | Trascinare sul taglio tra due clip (prima rifilare le clip, così c'è materiale per la transizione) |
| Aprire | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | Fare clic sulla transizione › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

Finché non scegli un preset, Resolve mostra una scacchiera. Per tornare a Resolve premi <kbd>F12</kbd> oppure chiudi la finestra di Vitascene e rispondi **Yes** alla domanda.

> :bulb: **Vitascene OFX è un prodotto separato.** Se l'hai installato anche, in **Open FX** vedi altri 51 gruppi il cui nome inizia con «Vitascene», ad esempio **Vitascene Film Look FX / Film Look**. Lì ogni preset è un effetto pronto con il suffisso «-- Vitascene», senza finestra Vitascene e senza **Edit...**. Questi effetti non fanno parte di Vitascene Full o LE (vedi [Vitascene e Vitascene OFX](#vitascene-ofx)).
>
> Il Vitascene regolabile si trova sempre in **Open FX** › **proDAD** › **Vitascene v6**. Pagine del prodotto: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html), [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html), [proDAD per DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

Informazioni sul prodotto: [proDAD per VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | Filtro | Transizione |
|---|---|---|
| Posizione | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| Inserire | Trascinare sulla clip | Trascinare tra due clip sovrapposte |
| Scegliere il preset | Nella finestra **Video Event FX**, dall'elenco dei preset | Nella finestra della transizione, dall'elenco dei preset |


C'è una voce per gruppo, ad es. **Vitascene Film Look**. I singoli preset del gruppo si scelgono in VEGAS come preset.


## <a name="F.6"></a> *F.6* Wondershare Filmora

Ogni preset compare come effetto a sé, ordinato per pacchetto di effetti e gruppo. Anche qui i preset si applicano così come sono; la finestra di Vitascene non si apre.

| | Filtro | Transizione |
|---|---|---|
| Posizione | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| Inserire | Trascinare sulla clip | Trascinare tra due clip |


> :exclamation: Per il calcolo rapido sulla scheda grafica, in Filmora deve essere attivo **Use GPU**.


## <a name="F.7"></a> *F.7* Pinnacle Studio

Informazioni sul prodotto: [proDAD per Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | Filtro | Transizione |
|---|---|---|
| Posizione | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| Inserire | Trascinare sulla clip | Trascinare alla fine di una clip |
| Aprire | Doppio clic sulla linea magenta nella clip › **Edit** | Clic destro sulla transizione › **Transition effects** › **Edit** › **Edit** |


Dopo il ritorno da Vitascene, conferma la finestra di dialogo di Studio con **OK**.


## <a name="F.8"></a> *F.8* Scheda grafica

Vitascene calcola sempre sulla scheda grafica. Se le immagini vengono scambiate con il programma di montaggio anche direttamente sulla scheda grafica dipende dal programma e dalle sue impostazioni:

| Programma di montaggio | Via veloce |
|---|---|
| Adobe Premiere Pro | Motore di rendering **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | Elaborazione GPU **CUDA** o **OpenCL** |
| MAGIX | automatico |
| Wondershare Filmora | Attivare **Use GPU** |
| VEGAS Pro, EDIUS, Pinnacle Studio | Scambio tramite la memoria principale |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Aiuto, informazioni, aggiornamenti

Nel menu **Aiuto** trovi:

| Comando | Funzione |
|---|---|
| **Guida ...** | Aprire questo manuale (<kbd>F1</kbd>) |
| **A proposito di Vitascene ...** | Mostrare versione e licenza |
| **Attiva...** / **Carica file di licenza ...** | Sbloccare Vitascene |
| **Servizio di aggiornamento ...** | Cercare una versione più recente |
| **Supporto tecnico via email ...** | Preparare una richiesta di assistenza |
| **Apri la homepage di Vitascene ...** | Consigli, FAQ e novità |

Su Internet:

- Domande frequenti: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Manuali e tutorial: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Contattare l'assistenza: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* Scorciatoie da tastiera

| Tasti | Funzione | Vedi anche |
|:---|:---|:---|
| <kbd>F12</kbd> | Salvare e tornare al programma di montaggio | [*F*](#F) |
| <kbd>F1</kbd> | Aprire il manuale | [*G*](#G) |
| <kbd>Spazio</kbd> | Avviare e fermare la riproduzione | [*D.1*](#D.1) |
| <kbd>Canc</kbd> | Eliminare il fotogramma chiave al cursore temporale | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | Ingrandire / ridurre l'anteprima | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Annulla | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | Salvare il progetto | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | Aprire un progetto | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | Uscire | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* Pacchetti di effetti

Vitascene 6 contiene 1.972 preset: 294 filtri e 1.678 transizioni in 20 pacchetti di effetti.

### Filtri

| Pacchetto | Preset | Contenuto |
|---|---:|---|
| Film Look FX | 63 | Look cinematografici, look estremi e pellicola d'epoca |
| Art Look FX | 43 | Look di pellicola colorati, look artistici e di contrasto |
| Defocus/Blur FX | 15 | Sfocatura e bokeh |
| Photo Frame FX | 36 | Cornici, maschere e picture-in-picture |
| Lights/Reflections FX | 44 | Raggi di luce, scintillii, stelle, riflettore |
| Text/Logo FX | 74 | Raggi, luce, ombra, aura e smussatura per testi e loghi |
| View FX | 19 | Vetro, sporco e tilt-shift |

### Transizioni

| Pacchetto | Preset | Contenuto |
|---|---:|---|
| Text | 48 | Transizioni con effetto testo |
| Only IN/OUT | 172 | Effetti solo per l'entrata o l'uscita |
| Defocus and Blur | 25 | Transizioni morbide con sfocatura e bokeh |
| Glitch | 316 | Disturbi digitali |
| Seamless | 671 | Transizioni senza interruzioni con movimento |
| Spectral | 153 | Spettri di colore e rifrazione |
| Ripples | 43 | Onde e cerchi |
| Lights and Reflections | 68 | Brillantini, scintillii, luce e raggi |
| Glow | 37 | Tendine luminose |
| Fire and Ice | 33 | Bruciatura, gelo, arcobaleno |
| Misc | 31 | Forme, radiale e varie |
| Classics | 24 | Tendine classiche |
| Stripe | 57 | Strisce, mattoni, eco, ventaglio, foglie, scie |
