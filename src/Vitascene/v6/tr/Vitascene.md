<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-17 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (tr). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/tr.json).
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

![](./m/splash.png "proDAD Vitascene 6 başlangıç ekranı")

Vitascene, video düzenleme programınız için bir ışık ve görüntü efektleri koleksiyonudur. Vitascene'i bir klipte **filtre** olarak ya da iki klip arasında **geçiş** olarak kullanırsınız. Yaklaşık 2.000 hazır şablon bulunur: film görünümleri, bulanıklık ve ışık hüzmelerinden metin ve logo efektlerine ve yüzlerce geçişe kadar.

Kullanımı kolaydır: şablonu seçin, gerekirse ayarlayın, bitti. Daha ileri gitmek isteyenler efektleri birkaç kaydırıcıyla değiştirir veya anahtar karelerle zaman içinde canlandırır.

> Bu belge Holger Burkarth tarafından yapay zekâ desteğiyle yazılmıştır.

> :bulb: Bu sürümde Vitascene ve video düzenleme programlarının arayüzündeki adlar İngilizce olarak verilmiştir.


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> İçindekiler

+ [*p.2* Vitascene 6'daki yenilikler](#new-features)
+ [*p.3* Sistem gereksinimleri](#system-requirements)
+ [*p.4* Kurulum ve etkinleştirme](#activation)
+ [*p.5* Ana arayüz](#MainUI)
+ [*W* Atölyeler](#workshops)
+ [*A* Gezinme](#A)
+ [*B* Efekti ayarlama](#B)
+ [*C* Önizleme](#C)
+ [*D* Zaman çizelgesi ve anahtar kareler](#D)
+ [*E* Proje ve ayarlar](#E)
+ [*F* Video düzenleme programında Vitascene](#F)
+ [*G* Yardım, bilgi, güncellemeler](#G)
+ [*X.1* Klavye kısayolları](#short-cuts)
+ [*X.2* Efekt paketleri](#effect-packs)
+ [*X.3* proDAD hakkında, iletişim, telif hakkı](#prodad)


<div style="page-break-after: always;"></div>

## *p.2* <a name="new-features"></a> Vitascene 6'daki yenilikler

Vitascene 5'e göre değişikliklerin çoğu arka planda gerçekleşti:

- **Ekran kartı sayesinde daha hızlı:** Vitascene artık Direct3D 11 ile hesaplar. Video düzenleme programı izin verdiğinde görüntüler doğrudan ekran kartı üzerinde aktarılır (ör. Adobe Premiere Pro'da CUDA, DaVinci Resolve'da OpenCL veya CUDA). Önizleme ve dışa aktarma böylece belirgin şekilde hızlanır.
- **Daha yüksek renk derinliği:** Premiere Pro, DaVinci Resolve ve VEGAS Pro'da Vitascene görüntüleri 32 bit kayan noktalı olarak da işler.
- **Yeni video düzenleme programları:** Vitascene artık Wondershare Filmora'da ve bilinen programların güncel sürümlerinde de çalışır (bkz. [*F* Video düzenleme programında Vitascene](#F)).
- **Yenilenmiş arayüz:** koyu ve daha sade tasarım, yeni simgeler ve şablonlarda arama.

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.3* <a name="system-requirements"></a> Sistem gereksinimleri

- Windows 10 veya 11, 64 bit
- Direct3D 11 destekli ekran kartı
- Desteklenen video düzenleme programlarından biri (bkz. [*F*](#F))

Güncel bilgileri ürün sayfasında bulabilirsiniz: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Link auf die Produktseite von Vitascene 6 umstellen. -->


## *p.4* <a name="activation"></a> Kurulum ve etkinleştirme

Kurulum programı Vitascene'i yükler ve bulunan tüm video düzenleme programları için eklentileri ayarlar. Ardından programın Vitascene efektlerini bulması için onu yeniden başlatın.

- Deneme sürümü: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Eski sürümden yükseltme: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)

Lisans olmadan Vitascene deneme modunda çalışır: tüm efektleri deneyebilirsiniz, ancak sonuçta filigran bulunur. Kilidi açmak için **Help** menüsünde **Activate...** veya **Import licence file ...** komutunu seçin (bkz. [*G*](#G)).


<div style="page-break-after: always;"></div>

# *p.5* <a name="MainUI"></a> Ana arayüz

Vitascene, video düzenleme programından kendi penceresinde açılır. Bağımsız sürüm de aynı arayüze sahiptir.

![Ana pencere](./m/mainui.png "A'dan G'ye alanlarla Vitascene 6 ana penceresi")

+ [*A* Gezinme](#A): Vitascene'in alanlarını ve sayfalarını seçme
+ [*B* Efekti ayarlama](#B): şablon seçme ve kaydırıcıları ayarlama
+ [*C* Önizleme](#C): sonucu değerlendirme
+ [*D* Zaman çizelgesi ve anahtar kareler](#D): oynatma, zaman noktası seçme, zaman içinde değişiklikler
+ [*E* Proje ve ayarlar](#E): menü çubuğu ve araç çubuğu
+ [*F* Video düzenleme programında Vitascene](#F): efekti ekleme ve geri dönme
+ [*G* Yardım, bilgi, güncellemeler](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Atölyeler

+ [*W.1* Hızlı başlangıç](#workshop-quick-start)
+ [*W.2* Filtreyi anahtar karelerle canlandırma](#workshop-keyframes)
+ [*W.3* Geçişi ayarlama](#workshop-transition)
+ [*W.4* Kendi şablonunuzu kaydetme](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* Hızlı başlangıç

Bir klibe Vitascene filtresini şöyle uygularsınız. Örnek olarak Adobe Premiere Pro kullanılmıştır; diğer programlarda öğeleri [*F*](#F) bölümünde belirtilen yerde bulursunuz.

> :exclamation: Atölyeler Vitascene penceresini kullanır. DaVinci Resolve'da bunun için **Vitascene v6** efektini kullanın (bkz. [*F.4*](#F.4)). Wondershare Filmora'da şablonlar doğrudan programda seçilir ve ayrıca ayarlanmaz (bkz. [*F.6*](#F.6)).

> 1. **Vitascene** efektini video efektlerinden (**proDAD** klasörü) zaman çizelgesindeki bir klibe sürükleyin.

> 2. Klibin efekt ayarlarındaki düğmeyle Vitascene'i açın.

> 3. Şablon listesinin üstünden bir grup seçin, ör. **Film Look**. Bir küçük resme tıklamak efekti hemen [*C* Önizleme](#C) alanında gösterir.

![](./m/workshop-quickstart-2.png "Şablon seçme")

> :bulb: Şablonların üzerindeki arama alanı efektleri adlarına göre bulur, ör. "Heart".

> 4. Gerekirse efekti ayarlayın, ör. parlaklık veya güç (bkz. [*B* Efekti ayarlama](#B)).

> 5. <kbd>F12</kbd> tuşuyla veya **back to the editing program** düğmesiyle geri dönün. Vitascene bu sırada ayarları otomatik olarak klibe kaydeder.

![](./m/workshop-quickstart-3.png "Video düzenleme programına geri dönme")

Efekti daha sonra değiştirmek için Vitascene'i klibin efekt ayarlarından yeniden açın.


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* Filtreyi anahtar karelerle canlandırma

Bir efektin tüm süre boyunca aynı kalması gerekmez. Anahtar karelerle örneğin yavaşça belirmesini sağlayabilirsiniz. Örnek: bir yazının arkasında giderek güçlenen ışık hüzmeleri (**Rays**).

> 1. Vitascene'i klibe uygulayın ve **Text/Logo + Rays** grubundan bir şablon seçin (bkz. [*W.1*](#workshop-quick-start)).

> 2. Zaman çizelgesinin altında **Keyframes** seçeneğini açın.

![](./m/workshop-keyframes-1.png "Anahtar kareleri açma")

> 3. Zaman imlecini başa getirin. Hüzme yoğunluğu kaydırıcısını düşük bir değere çekin. Vitascene orada otomatik olarak bir anahtar kare oluşturur.

> 4. Zaman imlecini yaklaşık ortaya getirin ve aynı kaydırıcıyı yüksek bir değere çekin. İkinci bir anahtar kare oluşur.

![](./m/workshop-keyframes-2.png "Zaman çizelgesinde iki anahtar kare")

> 5. Efekti oynatın (<kbd>Boşluk</kbd> veya oynatma düğmesi). Hüzmeler iki anahtar kare arasında giderek güçlenir.

> 6. <kbd>F12</kbd> ile video düzenleme programına geri dönün.

> :bulb: Bir anahtar kareyi silmek için zaman imlecini üzerine getirip <kbd>Del</kbd> tuşuna basın. Ayrıntılar [*D.3*](#D.3) bölümündedir.


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* Geçişi ayarlama

> 1. **Vitascene**'i programın geçişlerinden iki klibin arasına sürükleyin (bkz. [*F*](#F)).

> 2. Geçişin ayarlarından Vitascene'i açın.

> 3. **Transition Group** içinden bir grup seçin, ör. **Shape Wipes**, ve bir şablona tıklayın.

![](./m/workshop-transition-1.png "Geçiş şablonu seçme")

> 4. Geçişi önizlemede oynatın. Zaman çizelgesinde A klibinin B klibine nasıl geçtiğini görürsünüz.

> 5. Örneğin ışığın rengini veya kenarın yumuşaklığını kaydırıcılarla değiştirin (bkz. [*B*](#B)).

> 6. <kbd>F12</kbd> ile video düzenleme programına geri dönün.

> :exclamation: Geçişin uzunluğunu video düzenleme programı belirler. Bunu Vitascene'de değil, orada değiştirin.


## <a name="workshop-own-preset"></a> *W.4* Kendi şablonunuzu kaydetme

Bir efekti istediğiniz gibi ayarladıysanız, onu kendi şablonunuz olarak kaydedip başka kliplerde yeniden kullanın.

> 1. Efekti tamamen ayarlayın.

> 2. Şablon listesinde yeni bir şablon olarak kaydedin ve bir ad verin.

> 3. Başka bir klipte şablonu aynı listede bulur ve tek tıklamayla uygularsınız.


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Gezinme

![](./m/ui-a.png "Gezinme")

Pencerenin solunda neyle çalışacağınızı seçersiniz. Gezinme alanı Vitascene'i iki şekilde gösterebilir:

- **Navigation bar:** sayfalar, genellikle çalışılan sırayla.
- **Tree view:** geçerli efektin tüm parçaları ağaç biçiminde.

Gezinme alanının altından ikisi arasında geçiş yaparsınız.

+ [*A.1* Alanlar](#A.1)
+ [*A.2* Geri ve ileri](#A.2)


## <a name="A.1"></a> *A.1* Alanlar

| Alan | Ne için |
|---|---|
| **Filter Presets** | Şablon seçme (geçişte geçiş şablonları) |
| **Video A** / **Video B** | Efektin kaynağı; video düzenleme programında klibin videosu |
| **Filter** | Asıl efektin kaydırıcıları, bkz. [*B*](#B) |
| **Color Adjustment** | Parlaklık, kontrast, doygunluk, ton, gama |
| **Preview** | Hesaplanmış önizleme oluşturma, bkz. [*C.3*](#C.3) |
| **Export** | Animasyon veya tek kareler çıkarma, bkz. [*E.2*](#E.2) |
| **Settings** | Bkz. [*E.3*](#E.3) |
| **Recently opened projects** | Önceki bir projeyi açma |


## <a name="A.2"></a> *A.2* Geri ve ileri

Bir web tarayıcısında olduğu gibi **Back** ve **Next** ile son ziyaret edilen sayfalar arasında geçiş yaparsınız. İki komut da **Extras** menüsündedir.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Efekti ayarlama

![](./m/ui-b.png "Şablonlar ve kaydırıcılar")

Üstte şablonları, altında seçilen efektin kaydırıcılarını görürsünüz. Her şablon eksiksiz bir efekttir; kaydırıcılar onu değiştirir.

+ [*B.1* Şablon seçme](#B.1)
+ [*B.2* Kaydırıcıları kullanma](#B.2)
+ [*B.3* Kaynak: Video A ve Video B](#B.3)
+ [*B.4* Renk düzeltme](#B.4)
+ [*B.5* Efekti askıya alma](#B.5)


## <a name="B.1"></a> *B.1* Şablon seçme

- Üstteki listeden bir grup seçersiniz, ör. **Film Look** veya **Sparkle**. Yanındaki ok üst gruba götürür.
- Bir küçük resme tıklamak şablonu uygular. Seçilen şablonun renkli bir çerçevesi vardır.
- Arama alanı şablonları adlarına göre bulur.
- Sağ üstteki düğmeyle listenin görünümünü seçersiniz (büyük veya küçük simgeler, liste).

> :bulb: Şablonların altında **Specialisation** kaydırıcısı bulunur. Sayfa değiştirmeden seçilen şablonun en önemli ayarlarını bir araya getirir.


## <a name="B.2"></a> *B.2* Kaydırıcıları kullanma

![](./m/slider.png "En küçük, başlangıç ve en büyük değer alanlarıyla kaydırıcı")

Kaydırıcının yanında her ayarın üç düğmesi ve bir sayı alanı vardır:

- **Kaydırıcıyı sürüklemek:** değeri kabaca değiştirir.
- **Sol ve sağ düğme:** en küçük veya en büyük olağan değere atlar.
- **Orta düğme (ör. "0 %" veya "neutral"):** ayarı başlangıç değerine döndürür.
- **Sayı alanı:** değeri tam olarak girer; yanındaki küçük oklar adım adım değiştirir.

**Keyframes** açıksa her değişiklik geçerli zaman noktasında bir anahtar kare oluşturur (bkz. [*D.3*](#D.3)).


## <a name="B.3"></a> *B.3* Kaynak: Video A ve Video B

Video düzenleme programında **Video A**, filtrenin uygulandığı kliptir. Geçişte **Video A** birinci, **Video B** ikinci kliptir. Normalde burada bir şey ayarlamanız gerekmez.

**Type of fill** altında video yerine düz bir renk (**single-colour**) veya bir **Image / animation** kullanabilirsiniz, ör. bir logoya efekt vermek için.


## <a name="B.4"></a> *B.4* Renk düzeltme

**Brightness**, **Contrast**, **Saturation**, **Hue** ve **Gamma** ile sonucu videonuza uyarlarsınız. Ortadaki **neutral** düğmesi her değeri sıfırlar.


## <a name="B.5"></a> *B.5* Efekti askıya alma

Videoyu efektsiz görmek için önizlemenin üzerindeki **Suspend Effect** düğmesini basılı tutun. Böylece önceki ve sonraki hâli hızla karşılaştırırsınız.


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Önizleme

![](./m/ui-c.png "Önizleme")

Önizleme, geçerli zaman noktasındaki sonucu gösterir. Üstünde zaman konumu ve seçilen şablonun adı yer alır.

+ [*C.1* Görüntü boyutu](#C.1)
+ [*C.2* Görüntü kalitesi](#C.2)
+ [*C.3* Hesaplanmış önizleme](#C.3)


## <a name="C.1"></a> *C.1* Görüntü boyutu

Araç çubuğundaki yüzde alanı (ör. **50%**) görüntünün ne kadar büyük gösterileceğini belirler. Boyutu <kbd>+</kbd> ve <kbd>-</kbd> ile de değiştirebilirsiniz.


## <a name="C.2"></a> *C.2* Görüntü kalitesi

**Display** menüsünde **slow - fast**, **Medium**, **Good** ve **high quality - final result** arasında seçim yaparsınız. Düşük kalite önizlemeyi daha akıcı yapar; video düzenleme programındaki sonucu etkilemez.


## <a name="C.3"></a> *C.3* Hesaplanmış önizleme

Bir efekt akıcı oynatmak için fazla ağırsa, gezinmedeki **Preview** ile bir önizleme animasyonu hesaplayın. Bu animasyon daha sonra tam hızda oynar.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Zaman çizelgesi ve anahtar kareler

![](./m/ui-d.png "Oynatma ve zaman çizelgesi")

+ [*D.1* Oynatma](#D.1)
+ [*D.2* Zaman çizelgesi](#D.2)
+ [*D.3* Anahtar kareler](#D.3)


## <a name="D.1"></a> *D.1* Oynatma

Ortadaki düğme oynatmayı başlatır ve durdurur; dıştaki iki düğme başa veya sona atlar. Alttaki satır geçerli konumu, ulaşılan kare hızını ve oynatılan aralığı gösterir, ör. "Play: 1,43 (46 fps) 0,0 - 2,0".


## <a name="D.2"></a> *D.2* Zaman çizelgesi

Zaman çizelgesi efektin uzunluğunu temsil eder. Kırmızı dikey çizgi zaman imlecidir; bir zaman noktası seçmek için sürükleyin. Uçlardaki iki işaret oynatılan aralığı sınırlar.

> :exclamation: Video düzenleme programında uzunluğu klip veya geçiş belirler. Vitascene'de değiştiremezsiniz.


## <a name="D.3"></a> *D.3* Anahtar kareler

Anahtar karelerle bir efekti zaman içinde değiştirirsiniz.

- **Açma:** zaman çizelgesinin altındaki **Keyframes** onay kutusu.
- **Ekleme:** zaman imlecini istediğiniz noktaya getirin, ardından bir ayarı değiştirin. Anahtar kare zaman çizelgesinde bir eşkenar dörtgen olarak görünür.
- **Değiştirme:** zaman imlecini anahtar kareye getirin ve ayarı değiştirin.
- **Silme:** zaman imlecini anahtar kareye getirin ve <kbd>Del</kbd> tuşuna basın.

İki anahtar kare arasındaki değerleri Vitascene kendisi hesaplar; böylece efekt düzgün biçimde değişir. **Keyframes** kapalıysa her değişiklik tüm süre için geçerlidir.

[*W.2*](#workshop-keyframes) atölyesi adım adım bir örnek gösterir.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Proje ve ayarlar

![](./m/ui-e.png "Menü çubuğu ve araç çubuğu")

+ [*E.1* Proje](#E.1)
+ [*E.2* Dışa aktarma](#E.2)
+ [*E.3* Ayarlar](#E.3)
+ [*E.4* Geri alma ve yineleme](#E.4)


## <a name="E.1"></a> *E.1* Proje

Video düzenleme programında Vitascene ayarlarını klibe kaydeder. Ayrı bir projeye yalnızca bir efekti saklamak veya paylaşmak istediğinizde ihtiyaç duyarsınız. Komutlar **File** menüsünde ve araç çubuğundadır:

| Komut | İşlev |
|---|---|
| **New project** | Boş bir efektle başlama |
| **Open ...** | Kaydedilmiş bir Vitascene projesini yükleme |
| **Save** / **Save as ...** | Projeyi kaydetme |
| **Append project ...** | Başka bir projeyi sona ekleme |
| **back to the editing program** | Kaydedip programa geri dönme (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* Dışa aktarma

**Export** altında efekti **Animation** (video dosyası) veya **Single frames** (görüntü dizisi) olarak çıkarırsınız. Bu, efekti video düzenleme programının dışında kullanmak istediğinizde işe yarar, ör. arka plan olarak. Eklenti olarak normal kullanımda işlemeyi video düzenleme programı yapar; dışa aktarma gerekmez.


## <a name="E.3"></a> *E.3* Ayarlar

### <a name="E.3.1"></a> *E.3.1* Görüntü ve animasyonlar için arama yolları

Projeler kullanılan görüntüleri ve animasyonları içermez, yalnızca yollarını içerir. Bir projeyi başka bir bilgisayarda açtığınızda Vitascene eksik dosyaları burada listelenen klasörlerde arar. **New** ile klasör ekler, **Remove** ile kaldırırsınız.

> :exclamation: Alt klasörlerde arama yapılmaz.


## <a name="E.4"></a> *E.4* Geri alma ve yineleme

<kbd>Ctrl</kbd>+<kbd>Z</kbd> son adımı geri alır; **Edit** menüsündeki **Redo** onu geri getirir.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Video düzenleme programında Vitascene

Vitascene tüm video düzenleme programlarında aynı şekilde çalışır:

1. Vitascene **filtresini** bir klibe veya Vitascene **geçişini** iki klip arasına uygulayın.
2. Efekt ayarlarından Vitascene'i açın.
3. Şablon seçin ve ayarlayın.
4. <kbd>F12</kbd> ile geri dönün. Ayarlar klipte kayıtlı kalır.

Aşağıdaki bölümler öğeleri nerede bulacağınızı gösterir.

+ [*F.1* Adobe Premiere Pro](#F.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X ve Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* Ekran kartı](#F.8)

> :bulb: Desteklenen program sürümlerini [Video düzenleme programına göre eklentiler](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html) sayfasında bulabilirsiniz.

İşlem her yerde aynıdır. Yalnızca pencere ve menü adları farklıdır; bunlar her programın tablosunda yer alır.

**Filtre olarak**

![](./m/f-filter.png "Filtre olarak Vitascene")

1. Programın efekt penceresinde grubu açın (tablodaki **Konum**).
2. **Vitascene**'i klibe sürükleyin (**Ekleme**).
3. Efekt ayarlarında Vitascene penceresini açın (**Açma**).

**Geçiş olarak**

![](./m/f-transition.png "Geçiş olarak Vitascene")

1. Efekt penceresinde geçiş grubunu açın.
2. **Vitascene**'i iki klip arasına sürükleyin.
3. Geçişin ayarlarında Vitascene penceresini açın.

> :exclamation: DaVinci Resolve'da 2. adımda **Open FX** › **proDAD** altındaki **Vitascene v6** efektini seçin (bkz. [*F.4*](#F.4)). Wondershare Filmora'da 3. adım yoktur; orada her şablon ayrı bir efekttir (bkz. [*F.6*](#F.6)).

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


## <a name="F.1"></a> *F.1* Adobe Premiere Pro

Ürün bilgisi: [Adobe için proDAD](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

| | Filtre | Geçiş |
|---|---|---|
| Konum | **Effects** › **Video Effects** › **proDAD** | **Effects** › **Video Transitions** › **proDAD** |
| Ekleme | Klibe sürükleyin | İki klip arasına sürükleyin |
| Açma | **Effect Controls** › Vitascene › **Setup** | Geçişe tıklayın › **Effect Controls** › **Custom** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

Ürün bilgisi: [EDIUS için proDAD](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | Filtre | Geçiş |
|---|---|---|
| Konum | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| Ekleme | Klibe sürükleyin | İki klip arasına sürükleyin |
| Açma | **Information palette** içindeki öğeye çift tıklayın | **Information palette** içindeki öğeye çift tıklayın |


Vitascene'deki her değişikliği EDIUS önizlemesinde de hemen görürsünüz.


## <a name="F.3"></a> *F.3* MAGIX Video Pro X ve Video deluxe

Ürün bilgisi: [MAGIX için proDAD](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | Filtre | Geçiş |
|---|---|---|
| Konum | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| Ekleme | Klibi seçin, ardından **Vitascene**'e tıklayın | Üst üste binen iki klibin geçişine sürükleyin |
| Açma | Hemen başlar | Geçişe sağ tıklayın › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

Ürün bilgisi: [DaVinci Resolve için proDAD](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

Resolve'da **Vitascene v6** efektiyle çalışırsınız. **Edit...** ile şablonu seçip ayarladığınız Vitascene penceresi açılır.

| | Filtre | Geçiş |
|---|---|---|
| Konum | **Edit** sayfası › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | **Edit** sayfası › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| Ekleme | Klibe sürükleyin | İki klip arasındaki kesme noktasına sürükleyin (geçiş için malzeme kalması amacıyla klipleri önce kısaltın) |
| Açma | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | Geçişe tıklayın › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

Siz bir şablon seçene kadar Resolve dama tahtası deseni gösterir. Resolve'a <kbd>F12</kbd> ile veya Vitascene penceresini kapatıp soruyu **Yes** ile yanıtlayarak dönersiniz.

> :bulb: **Vitascene Instant-FX:** ikinci bir kurulumla Vitascene'i ek olarak hazır efektler koleksiyonu biçiminde yükleyebilirsiniz. Bu durumda her şablon, **Vitascene Film Look FX / Film Look** gibi 51 gruba dağılmış ve "-- Vitascene" ekiyle ayrı bir öğe olarak görünür. Bu efektler olduğu gibi uygulanır; **Edit...** düğmeleri yoktur.
>
> Her ikisi de yüklüyse, düzenlenebilir Vitascene'i her zaman **Open FX** › **proDAD** › **Vitascene v6** altında bulursunuz. "Vitascene" ile başlayan gruplar Instant-FX'e aittir. Ürün bilgisi: [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

Ürün bilgisi: [VEGAS Pro için proDAD](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | Filtre | Geçiş |
|---|---|---|
| Konum | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| Ekleme | Klibe sürükleyin | Üst üste binen iki klip arasına sürükleyin |
| Şablon seçme | **Video Event FX** penceresinde ön ayar listesinden | Geçiş penceresinde ön ayar listesinden |


Her grup için bir öğe vardır, ör. **Vitascene Film Look**. Grubun tek tek şablonlarını VEGAS'ta ön ayar olarak seçersiniz.


## <a name="F.6"></a> *F.6* Wondershare Filmora

Her şablon, efekt paketine ve gruba göre sıralanmış ayrı bir efekt olarak görünür. Burada da şablonlar olduğu gibi uygulanır; Vitascene penceresi açılmaz.

| | Filtre | Geçiş |
|---|---|---|
| Konum | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| Ekleme | Klibe sürükleyin | İki klip arasına sürükleyin |


> :exclamation: Ekran kartında hızlı hesaplama için Filmora'da **Use GPU** açık olmalıdır.


## <a name="F.7"></a> *F.7* Pinnacle Studio

Ürün bilgisi: [Pinnacle için proDAD](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | Filtre | Geçiş |
|---|---|---|
| Konum | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| Ekleme | Klibe sürükleyin | Bir klibin sonuna sürükleyin |
| Açma | Klipteki macenta çizgiye çift tıklayın › **Edit** | Geçişe sağ tıklayın › **Transition effects** › **Edit** › **Edit** |


Vitascene'den döndükten sonra Studio iletişim kutusunu **OK** ile onaylayın.


## <a name="F.8"></a> *F.8* Ekran kartı

Vitascene her zaman ekran kartında hesaplar. Görüntülerin programla ayrıca doğrudan ekran kartı üzerinde aktarılıp aktarılmadığı programa ve ayarlarına bağlıdır:

| Video düzenleme programı | Hızlı yol |
|---|---|
| Adobe Premiere Pro | **Mercury Playback Engine GPU Acceleration (CUDA)** oluşturucusu |
| DaVinci Resolve | GPU işleme **CUDA** veya **OpenCL** |
| MAGIX | otomatik |
| Wondershare Filmora | **Use GPU** seçeneğini açın |
| VEGAS Pro, EDIUS, Pinnacle Studio | Aktarım ana bellek üzerinden |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Yardım, bilgi, güncellemeler

**Help** menüsünde şunları bulursunuz:

| Komut | İşlev |
|---|---|
| **Manual ...** | Bu kılavuzu açma (<kbd>F1</kbd>) |
| **About Vitascene ...** | Sürüm ve lisansı gösterme |
| **Activate...** / **Import licence file ...** | Vitascene'in kilidini açma |
| **Service update ...** | Daha yeni bir sürüm arama |
| **In case of problems, please send us an E-mail...** | Destek talebi hazırlama |
| **Open Vitascene homepage...** | İpuçları, SSS ve haberler |

İnternette:

- Sık sorulan sorular: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Kılavuzlar ve eğitimler: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Destekle iletişim: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* Klavye kısayolları

| Tuşlar | İşlev | Ayrıca bkz. |
|:---|:---|:---|
| <kbd>F12</kbd> | Kaydedip programa geri dönme | [*F*](#F) |
| <kbd>F1</kbd> | Kılavuzu açma | [*G*](#G) |
| <kbd>Boşluk</kbd> | Oynatmayı başlatma ve durdurma | [*D.1*](#D.1) |
| <kbd>Del</kbd> | Zaman imlecindeki anahtar kareyi silme | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | Önizlemeyi büyütme / küçültme | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Geri alma | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | Projeyi kaydetme | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | Proje açma | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | Çıkış | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* Efekt paketleri

Vitascene 6, 20 efekt paketinde 1.972 şablon içerir: 294 filtre ve 1.678 geçiş.

### Filtreler

| Paket | Şablon | İçerik |
|---|---:|---|
| Film Look FX | 63 | Sinema görünümleri, uç görünümler ve eski film |
| Art Look FX | 43 | Renklendirilmiş film görünümleri, sanat ve kontrast görünümleri |
| Defocus/Blur FX | 15 | Bulanıklık ve bokeh |
| Photo Frame FX | 36 | Fotoğraf çerçeveleri, maskeler ve resim içinde resim |
| Lights/Reflections FX | 44 | Işık hüzmeleri, parıltılar, yıldızlar, spot ışığı |
| Text/Logo FX | 74 | Metin ve logolar için hüzme, ışık, gölge, aura ve pah |
| View FX | 19 | Cam, kir ve tilt-shift |

### Geçişler

| Paket | Şablon | İçerik |
|---|---:|---|
| Text | 48 | Metin etkili geçişler |
| Only IN/OUT | 172 | Yalnızca giriş veya çıkış için efektler |
| Defocus and Blur | 25 | Bulanıklık ve bokeh ile yumuşak geçişler |
| Glitch | 316 | Dijital bozulmalar |
| Seamless | 671 | Hareketli kesintisiz geçişler |
| Spectral | 153 | Renk tayfları ve ışık kırılması |
| Ripples | 43 | Dalgalar ve halkalar |
| Lights and Reflections | 68 | Simli parıltılar, ışık ve hüzmeler |
| Glow | 37 | Parlayan silme geçişleri |
| Fire and Ice | 33 | Yanma, buz, gökkuşağı |
| Misc | 31 | Şekiller, radyal ve diğerleri |
| Classics | 24 | Klasik geçişler |
| Stripe | 57 | Şeritler, tuğlalar, yankı, yelpaze, sayfa çevirme, izler |


<div style="page-break-after: always;"></div>

## *X.3* <a name="prodad"></a> proDAD hakkında

proDAD, 1990'dan bu yana video efektleri ve video düzenleme yazılımları geliştirmektedir; bunlar arasında Mercalli (stabilizasyon), Heroglyph (yazılar) ve Vitascene (ışık ve görüntü efektleri) bulunur. Ürünler hem bağımsız olarak hem de birçok video düzenleme programında eklenti olarak çalışır.

![proDAD Logo](./m/prodad.png "proDAD Logo")

### <a name="contact"></a> İletişim

- E-posta: [support@prodad.com](mailto:support@prodad.com)
- Telefon: +49 (0)7462 9459 0
- Posta: proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Almanya
- Web sitesi: [www.proDAD.com](https://www.prodad.com)
- İletişim formu: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> Telif hakkı

Copyright proDAD GmbH. Tüm hakları saklıdır.

Kurulum yaparak, kurulum programının gösterdiği lisans sözleşmesini kabul etmiş olursunuz. Adı geçen tüm ürünler ve markalar ilgili sahiplerinin ticari markalarıdır. Bu kılavuz büyük bir özenle hazırlanmıştır; ancak hatalar tamamen göz ardı edilemez. Teknik ve görsel değişiklik hakkı saklıdır.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Almanya * HRB 1077
