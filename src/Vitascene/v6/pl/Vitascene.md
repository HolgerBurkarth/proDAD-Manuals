<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (pl). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/pl.json).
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

![](./m/splash.png "Ekran startowy proDAD Vitascene 6")

Vitascene to oprogramowanie do efektów świetlnych i wideo. Działa jako samodzielny program i jako wtyczka w wielu programach do montażu, np. Adobe Premiere Pro, DaVinci Resolve, EDIUS, MAGIX i VEGAS Pro. Vitascene stosuje się jako **filtr** na klipie lub jako **przejście** między dwoma klipami.

Do dyspozycji jest prawie 2000 gotowych szablonów: wygląd filmowy, rozmycie i bokeh, promienie światła i odblaski, efekty dla tekstów i grafik z kanałem alfa oraz setki przejść, od wymazań, zbliżeń i zniekształceń po ponad 300 efektów glitch. Jasność, kontrast i kolor można dostosować i zmieniać w czasie za pomocą klatek kluczowych. Vitascene liczy na karcie graficznej i pokazuje podgląd w czasie rzeczywistym, także w wysokich rozdzielczościach do 8K.

Praca jest prosta: wybierz szablon, w razie potrzeby dopasuj go i gotowe.

Strona produktu: [https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Zmienić link na stronę Vitascene 6, gdy powstanie. Wstęp na podstawie strony V5 PRO (stan 18.12.2026). -->

---

**Twórca oprogramowania:** Holger Burkarth<br>
**Autor instrukcji:** Holger Burkarth. Dokumentację napisano z wykorzystaniem sztucznej inteligencji.<br>
**Holger Burkarth w sieci:** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: Dodać link do profilu LinkedIn Holgera. -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> Spis treści

+ [*p.2* O firmie proDAD](#prodad)
+ [*p.3* Kontakt i informacje prawne](#contact)
+ [*p.4* Nowości w Vitascene 6](#new-features)
+ [*p.5* Wymagania systemowe](#system-requirements)
+ [*p.6* Instalacja](#installation)
+ [*p.7* Aktywacja i licencje](#activation)
+ [*p.8* Główne okno](#MainUI)
+ [*W* Warsztaty](#workshops)
+ [*A* Nawigacja](#A)
+ [*B* Dostosowanie efektu](#B)
+ [*C* Podgląd](#C)
+ [*D* Oś czasu i klatki kluczowe](#D)
+ [*E* Projekt i ustawienia](#E)
+ [*F* Vitascene w programie do montażu](#F)
+ [*G* Pomoc, informacje, aktualizacje](#G)
+ [*X.1* Skróty klawiszowe](#short-cuts)
+ [*X.2* Pakiety efektów](#effect-packs)


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> O firmie proDAD

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD to niemiecka firma specjalizująca się w tworzeniu i sprzedaży wysokiej jakości oprogramowania do edycji wideo i obrazu. Od założenia w 1990 roku proDAD ugruntował swoją pozycję jako dostawca innowacyjnych rozwiązań do montażu wideo.

proDAD łączy doświadczenie w cyfrowej technice obrazu i wideo z własnym rozwojem oprogramowania. Produkty oferują narzędzia do optymalizacji, edycji i projektowania filmów i zdjęć: efekty, filtry, stabilizację i wiele więcej. Wyróżniają się prostą obsługą, wysoką wydajnością i doskonałą jakością, a nadają się zarówno dla początkujących, jak i dla profesjonalistów.

Jednym z głównych obszarów jest stabilizacja wideo. proDAD opracował kilka opatentowanych metod, które skutecznie redukują drgania i zapewniają stabilny, profesjonalny obraz. Z tej technologii korzysta wielu profesjonalistów w filmie, telewizji i sporcie.

proDAD ściśle współpracuje z wiodącymi producentami programów do montażu. Produkty są dostępne jako samodzielne programy, ale można je też płynnie zintegrować jako wtyczki z istniejącymi programami do montażu. Montażyści, filmowcy, youtuberzy i inni twórcy na całym świecie używają ich do tworzenia efektownych filmów.


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> Kontakt i informacje prawne

### Dane kontaktowe

W proDAD chętnie odpowiemy na wszystkie pytania dotyczące naszego programu.

- **E-mail:** [support@prodad.com](mailto:support@prodad.com)
- **Telefon:** +49 (0)7462 9459 0
- **Adres pocztowy:** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Niemcy
- **Strona internetowa:** [www.proDAD.com](https://www.prodad.com)
- **Formularz kontaktowy:** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> Licencja i prawa autorskie

**Vitascene** to zastrzeżony produkt programowy opracowany i rozpowszechniany przez proDAD GmbH. Copyright © 2027 proDAD GmbH. Wszelkie prawa zastrzeżone. Korzystanie z oprogramowania podlega warunkom licencyjnym proDAD GmbH. Wszystkie wymienione produkty i marki są znakami towarowymi ich właścicieli.

### Umowa licencyjna

- **Instalacja:** instalując oprogramowanie, akceptujesz warunki praw autorskich, umowę licencyjną i procedurę licencjonowania.
- **Użytkowanie:** proDAD GmbH udziela Ci prawa do używania tego produktu zgodnie z przeznaczeniem na jednym komputerze.
- **Odpowiedzialność:** zakres odpowiedzialności z tytułu jakichkolwiek roszczeń ogranicza się do wymiany lub ceny zakupu produktu. proDAD GmbH i jej licencjodawcy nie odpowiadają za szkody wynikające z niemożności korzystania z produktu.
- **Dokumentacja:** instrukcję przygotowano z najwyższą starannością; proDAD nie ponosi jednak odpowiedzialności za skutki nieprawidłowych danych lub informacji. Zmiany techniczne i wizualne zastrzeżone.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Niemcy * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Nowości w Vitascene 6

W porównaniu z Vitascene 5 najwięcej zmieniło się „pod maską”:

- **Szybciej dzięki karcie graficznej:** Vitascene liczy teraz z użyciem Direct3D 11. Jeśli program do montażu na to pozwala, Vitascene wymienia obrazy bezpośrednio na karcie graficznej (np. CUDA w Adobe Premiere Pro, OpenCL lub CUDA w DaVinci Resolve). Podgląd i eksport są dzięki temu wyraźnie szybsze.
- **Większa głębia kolorów:** w Premiere Pro, DaVinci Resolve i VEGAS Pro Vitascene przetwarza obrazy także w 32-bitowej precyzji zmiennoprzecinkowej.
- **Nowe programy do montażu:** Vitascene działa teraz także w Wondershare Filmora oraz w aktualnych wersjach znanych programów (zob. [*F* Vitascene w programie do montażu](#F)).
- **Szablony bezpośrednio w Premiere Pro:** wszystkie 1972 szablony są dostępne w panelu Effects programu Premiere Pro w **Presets** › **Vitascene**, każdy z obrazem podglądu (zob. [*F.1.1*](#F.1.1)).
- **Odnowiony interfejs:** ciemny, spokojniejszy wygląd, nowe ikony i wyszukiwanie w szablonach.

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.5* <a name="system-requirements"></a> Wymagania systemowe

- Windows 10 lub 11, 64-bitowy
- Karta graficzna z obsługą Direct3D 11
- Jeden z obsługiwanych programów do montażu (zob. [*F*](#F))

Aktualne dane znajdziesz na stronie produktu: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

## *p.6* <a name="installation"></a> Instalacja

Instalator instaluje Vitascene i konfiguruje wtyczki dla wszystkich znalezionych programów do montażu. Następnie uruchom ponownie program do montażu, aby znalazł efekty Vitascene.

- Wersja demonstracyjna: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Aktualizacja ze starszej wersji: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> Aktywacja i licencje

### <a name="activation-steps"></a> Aktywacja Vitascene

Po zakupie otrzymasz kod aktywacyjny (numer seryjny), przy dostawie elektronicznej e-mailem. Aby odblokować Vitascene:

> 1. Uruchom Vitascene jako samodzielny program lub jako wtyczkę z programu do montażu.

> 2. W menu **Pomoc** wybierz polecenie **Aktywuj...**.

![Menu Pomoc z poleceniem Aktywuj](./m/activate-menu.png)

> 3. Wpisz kod aktywacyjny i kliknij **Aktywuj**.

> :exclamation: Do aktywacji komputer potrzebuje połączenia z internetem. Jeśli się nie uda, sprawdź kod i ustawienia zabezpieczeń (np. zaporę) i spróbuj ponownie.

Jeden kod aktywacyjny obejmuje samodzielny program i wszystkie wtyczki. Jest aktywny na jednym komputerze. Aby przenieść Vitascene na inny komputer, zresetuj aktywację na swoim koncie klienta (zob. niżej) i aktywuj Vitascene na nowym komputerze tym samym kodem.

### <a name="account"></a> Konto klienta na prodad.com

Załóż konto klienta na [www.prodad.com](https://www.prodad.com), używając tego samego adresu e-mail co przy zakupie. Potwierdź konto linkiem z wiadomości potwierdzającej. Następnie w prawym górnym rogu, w **Moje konto** › **Moje zakupy**, znajdziesz:

- wszystkie kupione produkty z ich kodami aktywacyjnymi,
- przy każdym kodzie przycisk **Resetuj aktywację**. Kod staje się wtedy znowu wolny, np. dla nowego lub ponownie skonfigurowanego komputera.

- Zakładanie i potwierdzanie konta: [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- Samodzielne resetowanie aktywacji: [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- Zgubiony kod: [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

Jeśli otrzymałeś od pomocy technicznej plik licencji, wczytaj go poleceniem **Pomoc** › **Wczytaj plik licencji ...**.

<!-- TODO: Sprawdzić okno aktywacji w wersji 6.0. -->

### <a name="demo-mode"></a> Jak rozpoznać wersję demonstracyjną

Bez aktywacji Vitascene działa jako wersja demonstracyjna. Wszystkie efekty można wypróbować, ale wynik w programie do montażu ma znak wodny. Wersję demonstracyjną rozpoznasz po:

- **Pasek tytułu:** za nazwą programu widnieje **[niezarejestrowany]**.
- **Okno informacji:** w **Pomoc** › **O programie Vitascene ...** widnieje **Program nie został jeszcze zarejestrowany!** zamiast Twojego nazwiska jako licencjobiorcy.
- **Znak wodny** w podglądzie i w wyeksportowanym filmie.

Po aktywacji te oznaczenia znikają.

### <a name="licenses"></a> Licencje: Full i LE

| | Full | LE |
|---|---|---|
| Szablony | wszystkie 1972 (294 filtry, 1678 przejść) | wybór (Vitascene 5: ponad 320) |
| Samodzielny program i wtyczki | tak | tak |
| DaVinci Resolve: Vitascene z własnym oknem, szablony do dostosowania | tak | nie |

Ceny i dokładny zakres znajdziesz na [stronie produktu](https://www.prodad.com/VitaScene-V5-PRO-103685.html). Kupione licencje i kody widzisz na swoim [koncie klienta](#account).

### <a name="vitascene-ofx"></a> Vitascene i Vitascene OFX

Oprócz Vitascene (Full i LE) istnieje osobny produkt **Vitascene OFX** dla DaVinci Resolve i VEGAS Pro. Kupuje się go i instaluje oddzielnie.

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| Co otrzymujesz | jeden efekt, który otwiera okno Vitascene; tam wybierasz i dostosowujesz szablon | każdy szablon jako osobny, gotowy efekt w programie do montażu (w Resolve 51 grup) |
| Dostosowanie | szablon w pełni regulowany, z klatkami kluczowymi | tylko ustawienia programu do montażu, bez okna Vitascene |
| Samodzielny program | tak | nie |
| Programy do montażu | wszystkie z rozdziału [*F*](#F) | DaVinci Resolve, VEGAS Pro |
| Strona produktu | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

Ta instrukcja opisuje Vitascene. Gotowe efekty Vitascene OFX (nazywane też „Instant-FX”) nie są jej częścią.


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> Główne okno

Vitascene otwiera się z programu do montażu we własnym oknie. Wersja samodzielna ma ten sam interfejs.

![Główne okno](./m/mainui.png "Główne okno Vitascene 6 z obszarami od A do G")

+ [*A* Nawigacja](#A): wybór obszarów i stron Vitascene
+ [*B* Dostosowanie efektu](#B): wybór szablonów i ustawianie suwaków
+ [*C* Podgląd](#C): ocena wyniku
+ [*D* Oś czasu i klatki kluczowe](#D): odtwarzanie, wybór momentu, zmiany w czasie
+ [*E* Projekt i ustawienia](#E): pasek menu i pasek narzędzi
+ [*F* Vitascene w programie do montażu](#F): dodawanie efektu i powrót
+ [*G* Pomoc, informacje, aktualizacje](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Warsztaty

+ [*W.1* Szybki start](#workshop-quick-start)
+ [*W.2* Animowanie filtra klatkami kluczowymi](#workshop-keyframes)
+ [*W.3* Dostosowanie przejścia](#workshop-transition)
+ [*W.4* Zapisanie własnego szablonu](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* Szybki start

Tak nałożysz filtr Vitascene na klip. Przykładem jest Adobe Premiere Pro; w innych programach elementy znajdziesz w miejscu podanym w rozdziale [*F*](#F).

> :exclamation: Warsztaty korzystają z okna Vitascene. W DaVinci Resolve użyj do tego efektu **Vitascene v6** (zob. [*F.4*](#F.4)). W Wondershare Filmora szablony wybiera się bezpośrednio w programie i nie dostosowuje się ich dalej (zob. [*F.6*](#F.6)).

> :bulb: W Premiere Pro jest jeszcze szybciej: przeciągnij szablon bezpośrednio z **Presets** › **Vitascene** na klip (zob. [*F.1.1*](#F.1.1)).

> 1. Przeciągnij efekt **Vitascene** z efektów wideo (folder **proDAD**) na klip na osi czasu.

> 2. Otwórz Vitascene przyciskiem w ustawieniach efektu klipu.

> 3. Na górze listy szablonów wybierz grupę, np. **Film Look**. Kliknięcie miniatury od razu pokazuje efekt w [*C* Podglądzie](#C).

![](./m/workshop-quickstart-2.png "Wybór szablonu")

> :bulb: Pole **Szukaj** nad szablonami znajduje efekty po nazwie, np. „Heart”.

> 4. W razie potrzeby dopasuj efekt, np. jasność lub siłę (zob. [*B* Dostosowanie efektu](#B)).

> 5. Wróć klawiszem <kbd>F12</kbd> lub przyciskiem **powrót do programu montażowego**. Vitascene automatycznie zapisuje przy tym ustawienia w klipie.

![](./m/workshop-quickstart-3.png "Powrót do programu do montażu")

Aby później zmienić efekt, otwórz Vitascene ponownie w ustawieniach efektu klipu.


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* Animowanie filtra klatkami kluczowymi

Efekt nie musi być taki sam przez cały czas. Za pomocą klatek kluczowych możesz np. pozwolić mu powoli narastać. Przykład: promienie światła (**Rays**), które za napisem stają się coraz silniejsze.

> 1. Nałóż Vitascene na klip i wybierz szablon z grupy **Text/Logo + Rays** (zob. [*W.1*](#workshop-quick-start)).

> 2. Pod osią czasu włącz **Klatki kluczowe**.

![](./m/workshop-keyframes-1.png "Włączanie klatek kluczowych")

> 3. Ustaw znacznik czasu na początku. Przesuń suwak intensywności promieni na niską wartość. Vitascene automatycznie tworzy tam klatkę kluczową.

> 4. Ustaw znacznik czasu mniej więcej w środku i przesuń ten sam suwak na wysoką wartość. Powstaje druga klatka kluczowa.

![](./m/workshop-keyframes-2.png "Dwie klatki kluczowe na osi czasu")

> 5. Odtwórz efekt (<kbd>Spacja</kbd> lub przycisk odtwarzania). Promienie stopniowo nabierają siły między obiema klatkami kluczowymi.

> 6. Wróć do programu do montażu klawiszem <kbd>F12</kbd>.

> :bulb: Klatkę kluczową usuwasz, ustawiając na niej znacznik czasu i naciskając <kbd>Del</kbd>. Więcej w [*D.3*](#D.3).


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* Dostosowanie przejścia

> 1. Przeciągnij **Vitascene** z przejść programu między dwa klipy (zob. [*F*](#F)).

> 2. Otwórz Vitascene w ustawieniach przejścia.

> 3. Wybierz grupę w **Transition Group**, np. **Shape Wipes**, i kliknij szablon.

![](./m/workshop-transition-1.png "Wybór szablonu przejścia")

> 4. Odtwórz przejście w podglądzie. Na osi czasu widać, jak klip A przechodzi w klip B.

> 5. Zmień np. kolor światła lub miękkość krawędzi za pomocą suwaków (zob. [*B*](#B)).

> 6. Wróć do programu do montażu klawiszem <kbd>F12</kbd>.

> :exclamation: Długość przejścia określa program do montażu. Zmieniaj ją tam, nie w Vitascene.


## <a name="workshop-own-preset"></a> *W.4* Zapisanie własnego szablonu

Jeśli efekt jest ustawiony tak, jak chcesz, zapisz go jako własny szablon i używaj w innych klipach.

> 1. Ustaw efekt w całości.

> 2. Zapisz go na liście szablonów jako nowy szablon i nadaj mu nazwę.

> 3. W innym klipie znajdziesz szablon na tej samej liście i zastosujesz go jednym kliknięciem.


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Nawigacja

![](./m/ui-a.png "Nawigacja")

Po lewej stronie okna wybierasz, nad czym pracujesz. Nawigacja pokazuje Vitascene do wyboru jako:

- **Pasek nawigacji:** strony w kolejności, w jakiej zwykle się pracuje.
- **Widok drzewa:** wszystkie części bieżącego efektu w postaci drzewa.

Przełączasz je na dole nawigacji.

+ [*A.1* Obszary](#A.1)
+ [*A.2* Wstecz i dalej](#A.2)


## <a name="A.1"></a> *A.1* Obszary

| Obszar | Do czego służy |
|---|---|
| **Szablony filtrów** | Wybór szablonów (w przejściu: szablony przejść) |
| **Wideo A** / **Wideo B** | Źródło efektu; w programie do montażu wideo klipu |
| **Filtr** | Suwaki właściwego efektu, zob. [*B*](#B) |
| **Korekcja kolorów** | Jasność, kontrast, nasycenie, odcień, gamma |
| **Podgląd** | Utworzenie przeliczonego podglądu, zob. [*C.3*](#C.3) |
| **Eksportuj** | Zapis animacji lub pojedynczych klatek, zob. [*E.2*](#E.2) |
| **Ustawienia** | Zob. [*E.3*](#E.3) |
| **Ostatnio otwarte projekty** | Otwarcie wcześniejszego projektu |


## <a name="A.2"></a> *A.2* Wstecz i dalej

Podobnie jak w przeglądarce internetowej, poleceniami **Wstecz** i **Dalej** przechodzisz między ostatnio odwiedzanymi stronami. Oba polecenia są w menu **Dodatki**.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Dostosowanie efektu

![](./m/ui-b.png "Szablony i suwaki")

Na górze widać szablony, pod nimi suwaki wybranego efektu. Każdy szablon to kompletny efekt; suwaki go zmieniają.

+ [*B.1* Wybór szablonu](#B.1)
+ [*B.2* Obsługa suwaków](#B.2)
+ [*B.3* Źródło: Wideo A i Wideo B](#B.3)
+ [*B.4* Korekcja kolorów](#B.4)
+ [*B.5* Wstrzymanie efektu](#B.5)


## <a name="B.1"></a> *B.1* Wybór szablonu

- Listą na górze wybierasz grupę, np. **Film Look** lub **Sparkle**. Strzałka obok prowadzi do grupy nadrzędnej.
- Kliknięcie miniatury stosuje szablon. Wybrany szablon ma kolorową ramkę.
- Pole **Szukaj** znajduje szablony po nazwie.
- Przyciskiem w prawym górnym rogu wybierasz widok listy (duże lub małe ikony, lista).

> :bulb: Pod szablonami jest suwak **Specjalizacja**. Łączy on najważniejsze regulatory wybranego szablonu, bez przechodzenia na inną stronę.


## <a name="B.2"></a> *B.2* Obsługa suwaków

![](./m/slider.png "Suwak z polami minimum, wartości wyjściowej i maksimum")

Oprócz suwaka każdy regulator ma trzy przyciski i pole liczbowe:

- **Przeciąganie suwaka:** zgrubna zmiana wartości.
- **Lewy i prawy przycisk:** skok do najmniejszej lub największej typowej wartości.
- **Środkowy przycisk (np. „0 %” lub „neutralnie”):** przywraca wartość wyjściową.
- **Pole liczbowe:** dokładne wpisanie wartości; małe strzałki obok zmieniają ją krokowo.

Gdy włączone są **Klatki kluczowe**, każda zmiana tworzy klatkę kluczową w bieżącym momencie (zob. [*D.3*](#D.3)).


## <a name="B.3"></a> *B.3* Źródło: Wideo A i Wideo B

W programie do montażu **Wideo A** to klip, na którym jest filtr. W przejściu **Wideo A** to pierwszy, a **Wideo B** drugi klip. Zwykle nie trzeba tu nic ustawiać.

W polu **Rodzaj wypełnienia** zamiast wideo możesz użyć jednolitego koloru (**jednokolorowe**) lub opcji **Obraz / animacja**, np. aby nadać efekt logo.


## <a name="B.4"></a> *B.4* Korekcja kolorów

Za pomocą **Jasność**, **Kontrast**, **Nasycenie**, **Odcień** i **Gamma** dopasowujesz wynik do swojego wideo. Środkowy przycisk **neutralnie** przywraca każdą wartość.


## <a name="B.5"></a> *B.5* Wstrzymanie efektu

Przytrzymaj przycisk **Wstrzymaj efekt** nad podglądem, aby zobaczyć wideo bez efektu. Tak szybko porównasz stan przed i po.


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Podgląd

![](./m/ui-c.png "Podgląd")

Podgląd pokazuje wynik w bieżącym momencie. Nad nim widać pozycję czasu i nazwę wybranego szablonu.

+ [*C.1* Rozmiar wyświetlania](#C.1)
+ [*C.2* Jakość wyświetlania](#C.2)
+ [*C.3* Przeliczony podgląd](#C.3)


## <a name="C.1"></a> *C.1* Rozmiar wyświetlania

Pole z wartością procentową na pasku narzędzi (np. **50%**) określa, jak duży jest wyświetlany obraz. Rozmiar możesz też zmieniać klawiszami <kbd>+</kbd> i <kbd>-</kbd>.


## <a name="C.2"></a> *C.2* Jakość wyświetlania

W menu **Wyświetlanie** wybierasz między **niska - szybko**, **Średnio**, **Dobra** i **wysoka jakość - wynik końcowy**. Niższa jakość sprawia, że podgląd jest płynniejszy; nie wpływa to na wynik w programie do montażu.


## <a name="C.3"></a> *C.3* Przeliczony podgląd

Jeśli efekt jest zbyt złożony, by odtwarzać go płynnie, przelicz animację podglądu w nawigacji, w obszarze **Podgląd**. Potem odtwarza się ona z pełną prędkością.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Oś czasu i klatki kluczowe

![](./m/ui-d.png "Odtwarzanie i oś czasu")

+ [*D.1* Odtwarzanie](#D.1)
+ [*D.2* Oś czasu](#D.2)
+ [*D.3* Klatki kluczowe](#D.3)


## <a name="D.1"></a> *D.1* Odtwarzanie

Środkowy przycisk uruchamia i zatrzymuje odtwarzanie; dwa zewnętrzne przeskakują na początek lub koniec. Wiersz poniżej pokazuje bieżącą pozycję, osiągniętą liczbę klatek na sekundę i odtwarzany zakres, np. „Play: 1,43 (46 fps) od 0,0 do 2,0”.


## <a name="D.2"></a> *D.2* Oś czasu

Oś czasu odpowiada długości efektu. Czerwona pionowa linia to znacznik czasu; przeciągnij go, aby wybrać moment. Dwa znaczniki na końcach ograniczają odtwarzany zakres.

> :exclamation: W programie do montażu długość określa klip lub przejście. W Vitascene nie można jej zmienić.


## <a name="D.3"></a> *D.3* Klatki kluczowe

Klatkami kluczowymi zmieniasz efekt w czasie.

- **Włączanie:** pole wyboru **Klatki kluczowe** pod osią czasu.
- **Ustawianie:** ustaw znacznik czasu w wybranym momencie, a następnie zmień regulator. Klatka kluczowa pojawi się jako romb na osi czasu.
- **Zmiana:** ustaw znacznik czasu na klatce kluczowej i przesuń regulator.
- **Usuwanie:** ustaw znacznik czasu na klatce kluczowej i naciśnij <kbd>Del</kbd>.

Między dwiema klatkami kluczowymi Vitascene sam oblicza wartości, więc efekt zmienia się płynnie. Gdy **Klatki kluczowe** są wyłączone, każda zmiana dotyczy całej długości.

Warsztat [*W.2*](#workshop-keyframes) pokazuje przykład krok po kroku.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Projekt i ustawienia

![](./m/ui-e.png "Pasek menu i pasek narzędzi")

+ [*E.1* Projekt](#E.1)
+ [*E.2* Eksport](#E.2)
+ [*E.3* Ustawienia](#E.3)
+ [*E.4* Cofanie i ponawianie](#E.4)


## <a name="E.1"></a> *E.1* Projekt

W programie do montażu Vitascene zapisuje swoje ustawienia w klipie. Własny projekt jest potrzebny tylko wtedy, gdy chcesz zachować lub przekazać efekt. Polecenia są w menu **Plik** i na pasku narzędzi:

| Polecenie | Działanie |
|---|---|
| **Nowy projekt** | Rozpoczęcie od pustego efektu |
| **Otwórz ...** | Wczytanie zapisanego projektu Vitascene |
| **Zapisz** / **Zapisz jako ...** | Zapisanie projektu |
| **Dołącz projekt ...** | Dodanie innego projektu na końcu |
| **powrót do programu montażowego** | Zapisanie i powrót do programu (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* Eksport

W obszarze **Eksportuj** zapisujesz efekt jako **Animacja** (plik wideo) lub jako **Pojedyncze klatki** (sekwencja obrazów). Przydaje się to, gdy chcesz użyć efektu poza programem do montażu, np. jako tła. Przy zwykłym użyciu jako wtyczki renderuje program do montażu; eksport nie jest wtedy potrzebny.


## <a name="E.3"></a> *E.3* Ustawienia

### <a name="E.3.1"></a> *E.3.1* Ścieżki wyszukiwania obrazów i animacji

Projekty nie zawierają używanych obrazów i animacji, tylko ich ścieżki. Gdy otwierasz projekt na innym komputerze, Vitascene szuka brakujących plików w podanych tu folderach. Przyciskiem **Nowy** dodajesz folder, przyciskiem **Usuń** go usuwasz. Podfoldery nie są przeszukiwane.


## <a name="E.4"></a> *E.4* Cofanie i ponawianie

<kbd>Ctrl</kbd>+<kbd>Z</kbd> cofa ostatni krok; **Ponów** w menu **Edycja** przywraca go.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Vitascene w programie do montażu

Vitascene działa we wszystkich programach do montażu tak samo:

1. Nałóż **filtr** Vitascene na klip lub **przejście** Vitascene między dwa klipy.
2. Otwórz Vitascene w ustawieniach efektu.
3. Wybierz i dopasuj szablon.
4. Wróć klawiszem <kbd>F12</kbd>. Ustawienia pozostają zapisane w klipie.

Kolejne podrozdziały pokazują, gdzie znajdziesz poszczególne elementy.

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Szablony w panelu Effects](#F.1.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X i Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* Karta graficzna](#F.8)

> :bulb: Obsługiwane wersje programów podaje zestawienie [Wtyczki dla programów do montażu](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

Sposób postępowania jest wszędzie taki sam. Różnią się tylko nazwy okien i menu; podaje je tabela każdego programu.

**Jako filtr**

![](./m/f-filter.png "Vitascene jako filtr")

1. W oknie efektów programu otwórz grupę (**Miejsce** w tabeli).
2. Przeciągnij **Vitascene** na klip (**Dodanie**).
3. W ustawieniach efektu otwórz okno Vitascene (**Otwarcie**).

**Jako przejście**

![](./m/f-transition.png "Vitascene jako przejście")

1. W oknie efektów otwórz grupę przejść.
2. Przeciągnij **Vitascene** między dwa klipy.
3. W ustawieniach przejścia otwórz okno Vitascene.

> :exclamation: W DaVinci Resolve w kroku 2 wybierz efekt **Vitascene v6** w **Open FX** › **proDAD** (zob. [*F.4*](#F.4)). W Wondershare Filmora krok 3 odpada; tam każdy szablon jest osobnym efektem (zob. [*F.6*](#F.6)).

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

Informacje o produkcie: [proDAD dla Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Szablony w panelu Effects

W Premiere Pro wszystkie szablony Vitascene znajdziesz bezpośrednio w panelu **Effects** w **Presets** › **Vitascene**, każdy z obrazem podglądu. Od razu widzisz, jak działa szablon, i jednym przeciągnięciem nakładasz go na klip. Okno Vitascene nie jest do tego potrzebne.

**Szablony filtrów**

![](./m/f-premiere-presets-filter.png "Szablony filtrów w Premiere Pro")

1. W panelu **Effects** otwórz folder **Presets** › **Vitascene**.
2. W **Filters** otwórz grupę, np. **Film Look**.
3. Przeciągnij szablon na klip.

<div style="page-break-after: always;"></div>

**Szablony przejść**

![](./m/f-premiere-presets-transition.png "Szablony przejść w Premiere Pro")

1. W panelu **Effects** otwórz folder **Presets** › **Vitascene**.
2. W **Transitions** otwórz grupę, np. **Glow Wipes**.
3. Przeciągnij szablon na cięcie między dwoma klipami.

Foldery odpowiadają grupom w oknie Vitascene. Szablon filtra dodaje efekt **Vitascene**, szablon przejścia dodaje przejście **Vitascene Transition**. W przypadku przejścia grupę i szablon możesz zmienić też bezpośrednio w **Effect Controls**. Jeśli potem otworzysz okno Vitascene (zob. [*F.1.2*](#F.1.2)), wybrany szablon jest tam już zaznaczony i możesz go dostosować.

> :bulb: Polem wyszukiwania u góry panelu **Effects** znajdziesz szablon także po nazwie, np. „Glow Wipe”.

### <a name="F.1.2"></a> *F.1.2* Wstawianie i otwieranie efektu Vitascene

| | Filtr | Przejście |
|---|---|---|
| Miejsce | **Effects** › **Video Effects** › **proDAD** | **Effects** › **Video Transitions** › **proDAD** |
| Dodanie | Przeciągnij na klip | Przeciągnij między dwa klipy |
| Otwarcie | **Effect Controls** › Vitascene › **Setup** | Kliknij przejście › **Effect Controls** › **Custom** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

Informacje o produkcie: [proDAD dla EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | Filtr | Przejście |
|---|---|---|
| Miejsce | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| Dodanie | Przeciągnij na klip | Przeciągnij między dwa klipy |
| Otwarcie | Dwuklik na pozycji w **Information palette** | Dwuklik na pozycji w **Information palette** |


Każdą zmianę w Vitascene widać od razu także w podglądzie EDIUS.


## <a name="F.3"></a> *F.3* MAGIX Video Pro X i Video deluxe

Informacje o produkcie: [proDAD dla MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | Filtr | Przejście |
|---|---|---|
| Miejsce | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| Dodanie | Zaznacz klip, potem kliknij **Vitascene** | Przeciągnij na przejście dwóch nachodzących na siebie klipów |
| Otwarcie | Uruchamia się od razu | Prawy klik na przejściu › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

Informacje o produkcie: [proDAD dla DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

W Resolve efekt Vitascene nazywa się **Vitascene v6**. To kontener: przyciskiem **Edit...** otwierasz okno Vitascene, w którym wybierasz i dostosowujesz szablon.

| | Filtr | Przejście |
|---|---|---|
| Miejsce | Strona **Edit** › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | Strona **Edit** › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| Dodanie | Przeciągnij na klip | Przeciągnij na cięcie między dwoma klipami (najpierw skróć klipy, aby był materiał na przejście) |
| Otwarcie | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | Kliknij przejście › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

Dopóki nie wybierzesz szablonu, Resolve pokazuje szachownicę. Do Resolve wracasz klawiszem <kbd>F12</kbd> lub zamykając okno Vitascene i odpowiadając na pytanie **Yes**.

> :bulb: **Vitascene OFX to osobny produkt.** Jeśli również go zainstalowałeś, w **Open FX** zobaczysz 51 dodatkowych grup, których nazwa zaczyna się od „Vitascene”, np. **Vitascene Film Look FX / Film Look**. Każdy szablon jest w nich gotowym efektem z dopiskiem „-- Vitascene”, bez okna Vitascene i bez **Edit...**. Te efekty nie należą do Vitascene Full ani LE (zob. [Vitascene i Vitascene OFX](#vitascene-ofx)).
>
> Regulowane Vitascene znajdziesz zawsze w **Open FX** › **proDAD** › **Vitascene v6**. Strony produktów: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html), [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html), [proDAD dla DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

Informacje o produkcie: [proDAD dla VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | Filtr | Przejście |
|---|---|---|
| Miejsce | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| Dodanie | Przeciągnij na klip | Przeciągnij między dwa nachodzące na siebie klipy |
| Wybór szablonu | W oknie **Video Event FX** z listy ustawień | W oknie przejścia z listy ustawień |


Dla każdej grupy jest jedna pozycja, np. **Vitascene Film Look**. Poszczególne szablony grupy wybierasz w VEGAS jako ustawienia wstępne.


## <a name="F.6"></a> *F.6* Wondershare Filmora

Każdy szablon pojawia się jako osobny efekt, posortowany według pakietu efektów i grupy. Również tu stosuje się szablony bez zmian; okno Vitascene się nie otwiera.

| | Filtr | Przejście |
|---|---|---|
| Miejsce | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| Dodanie | Przeciągnij na klip | Przeciągnij między dwa klipy |


> :exclamation: Aby obliczenia na karcie graficznej były szybkie, w Filmora musi być włączona opcja **Use GPU**.


## <a name="F.7"></a> *F.7* Pinnacle Studio

Informacje o produkcie: [proDAD dla Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | Filtr | Przejście |
|---|---|---|
| Miejsce | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| Dodanie | Przeciągnij na klip | Przeciągnij na koniec klipu |
| Otwarcie | Dwuklik na purpurowej linii w klipie › **Edit** | Prawy klik na przejściu › **Transition effects** › **Edit** › **Edit** |


Po powrocie z Vitascene potwierdź okno dialogowe Studio przyciskiem **OK**.


## <a name="F.8"></a> *F.8* Karta graficzna

Vitascene zawsze liczy na karcie graficznej. To, czy obrazy są ponadto wymieniane z programem bezpośrednio na karcie graficznej, zależy od programu i jego ustawień:

| Program do montażu | Szybka ścieżka |
|---|---|
| Adobe Premiere Pro | Renderer **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | Przetwarzanie GPU **CUDA** lub **OpenCL** |
| MAGIX | automatycznie |
| Wondershare Filmora | Włącz **Use GPU** |
| VEGAS Pro, EDIUS, Pinnacle Studio | Wymiana przez pamięć operacyjną |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Pomoc, informacje, aktualizacje

W menu **Pomoc** znajdziesz:

| Polecenie | Działanie |
|---|---|
| **Instrukcja ...** | Otwarcie tej instrukcji (<kbd>F1</kbd>) |
| **O programie Vitascene ...** | Wersja i licencja |
| **Aktywuj...** / **Wczytaj plik licencji ...** | Odblokowanie Vitascene |
| **Aktualizacja serwisowa ...** | Wyszukanie nowszej wersji |
| **W razie problemów wyślij nam e-mail...** | Przygotowanie zgłoszenia do pomocy technicznej |
| **Otwórz stronę Vitascene ...** | Porady, FAQ i nowości |

W internecie:

- Najczęściej zadawane pytania: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Instrukcje i samouczki: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Kontakt z pomocą techniczną: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* Skróty klawiszowe

| Klawisze | Działanie | Zob. |
|:---|:---|:---|
| <kbd>F12</kbd> | Zapisanie i powrót do programu | [*F*](#F) |
| <kbd>F1</kbd> | Otwarcie instrukcji | [*G*](#G) |
| <kbd>Spacja</kbd> | Start i zatrzymanie odtwarzania | [*D.1*](#D.1) |
| <kbd>Del</kbd> | Usunięcie klatki kluczowej przy znaczniku czasu | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | Powiększenie / pomniejszenie podglądu | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Cofnij | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | Zapisanie projektu | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | Otwarcie projektu | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | Zakończenie | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* Pakiety efektów

Vitascene 6 zawiera 1972 szablony: 294 filtry i 1678 przejść w 20 pakietach efektów.

### Filtry

| Pakiet | Szablony | Zawartość |
|---|---:|---|
| Film Look FX | 63 | Wygląd kinowy, ekstremalny i starego filmu |
| Art Look FX | 43 | Barwione style filmowe, style artystyczne i kontrastowe |
| Defocus/Blur FX | 15 | Rozmycie i bokeh |
| Photo Frame FX | 36 | Ramki na zdjęcia, maski i obraz w obrazie |
| Lights/Reflections FX | 44 | Promienie światła, iskry, gwiazdy, światło punktowe |
| Text/Logo FX | 74 | Promienie, światło, cień, aura i fazowanie dla tekstów i logo |
| View FX | 19 | Szkło, zabrudzenia i tilt-shift |

### Przejścia

| Pakiet | Szablony | Zawartość |
|---|---:|---|
| Text | 48 | Przejścia z efektem tekstowym |
| Only IN/OUT | 172 | Efekty tylko do pojawiania się lub znikania |
| Defocus and Blur | 25 | Miękkie przejścia z rozmyciem i bokeh |
| Glitch | 316 | Zakłócenia cyfrowe |
| Seamless | 671 | Płynne przejścia z ruchem |
| Spectral | 153 | Widma barw i załamanie światła |
| Ripples | 43 | Fale i kręgi |
| Lights and Reflections | 68 | Brokat, iskry, światło i promienie |
| Glow | 37 | Świecące przejścia przesuwane |
| Fire and Ice | 33 | Przepalenie, szron, tęcza |
| Misc | 31 | Kształty, promieniowe i inne |
| Classics | 24 | Klasyczne przejścia |
| Stripe | 57 | Pasy, cegły, echo, wachlarz, kartkowanie, ślady |
