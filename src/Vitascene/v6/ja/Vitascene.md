<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-17 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (ja). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/ja.json).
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

![](./m/splash.png "proDAD Vitascene 6 のスタート画面")

Vitascene は、ビデオ編集ソフト用の光と映像のエフェクト集です。Vitascene はクリップに **フィルター** として、または 2 つのクリップの間に **トランジション** として適用します。約 2,000 種類のプリセットが用意されています。フィルムルック、ぼかし、光線から、テキストやロゴ用のエフェクト、数百種類のトランジションまで揃っています。

使い方は簡単です。プリセットを選び、必要に応じて調整すれば完成です。さらに凝りたい場合は、いくつかのスライダーでエフェクトを変更したり、キーフレームで時間とともに変化させたりできます。

> このドキュメントは Holger Burkarth が AI を活用して作成しました。

> :bulb: このバージョンでは、Vitascene およびビデオ編集ソフトの画面上の名称を英語で記載しています。


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> 目次

+ [*p.2* Vitascene 6 の新機能](#new-features)
+ [*p.3* 動作環境](#system-requirements)
+ [*p.4* インストールとアクティベーション](#activation)
+ [*p.5* メイン画面](#MainUI)
+ [*W* ワークショップ](#workshops)
+ [*A* ナビゲーション](#A)
+ [*B* エフェクトの調整](#B)
+ [*C* プレビュー](#C)
+ [*D* タイムラインとキーフレーム](#D)
+ [*E* プロジェクトと設定](#E)
+ [*F* ビデオ編集ソフトでの Vitascene](#F)
+ [*G* ヘルプ、情報、アップデート](#G)
+ [*X.1* ショートカットキー](#short-cuts)
+ [*X.2* エフェクトパック](#effect-packs)
+ [*X.3* proDAD について、お問い合わせ、著作権](#prodad)


<div style="page-break-after: always;"></div>

## *p.2* <a name="new-features"></a> Vitascene 6 の新機能

Vitascene 5 からの変更点は、主に内部の仕組みにあります。

- **グラフィックカードでより高速に:** Vitascene は Direct3D 11 で演算するようになりました。ビデオ編集ソフトが対応している場合、映像をグラフィックカード上で直接受け渡します (例: Adobe Premiere Pro の CUDA、DaVinci Resolve の OpenCL または CUDA)。これによりプレビューと書き出しが大幅に速くなります。
- **より高い色深度:** Premiere Pro、DaVinci Resolve、VEGAS Pro では、32 ビット浮動小数点でも映像を処理します。
- **新しいビデオ編集ソフト:** Wondershare Filmora と、主要ソフトの最新バージョンにも対応しました ([*F* ビデオ編集ソフトでの Vitascene](#F) を参照)。
- **新しい画面:** 落ち着いたダークデザイン、新しいアイコン、プリセット検索。

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.3* <a name="system-requirements"></a> 動作環境

- Windows 10 または 11 (64 ビット)
- Direct3D 11 対応グラフィックカード
- 対応ビデオ編集ソフトのいずれか ([*F*](#F) を参照)

最新情報は製品ページをご覧ください: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Link auf die Produktseite von Vitascene 6 umstellen. -->


## *p.4* <a name="activation"></a> インストールとアクティベーション

セットアップは Vitascene をインストールし、検出されたすべてのビデオ編集ソフトにプラグインを設定します。その後、ビデオ編集ソフトを再起動すると Vitascene のエフェクトが表示されます。

- 体験版: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- 旧バージョンからのアップグレード: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)

ライセンスがない場合、Vitascene は体験モードで動作します。すべてのエフェクトを試せますが、結果にはウォーターマークが入ります。ロックを解除するには、**Help** メニューの **Activate...** または **Import licence file ...** を選びます ([*G*](#G) を参照)。


<div style="page-break-after: always;"></div>

# *p.5* <a name="MainUI"></a> メイン画面

Vitascene はビデオ編集ソフトから専用のウィンドウで開きます。スタンドアロン版も同じ画面です。

![メインウィンドウ](./m/mainui.png "領域 A～G を示した Vitascene 6 のメインウィンドウ")

+ [*A* ナビゲーション](#A): Vitascene の領域とページを選ぶ
+ [*B* エフェクトの調整](#B): プリセットを選び、スライダーを設定する
+ [*C* プレビュー](#C): 結果を確認する
+ [*D* タイムラインとキーフレーム](#D): 再生、時間位置の選択、時間に沿った変化
+ [*E* プロジェクトと設定](#E): メニューバーとツールバー
+ [*F* ビデオ編集ソフトでの Vitascene](#F): エフェクトの適用と戻り方
+ [*G* ヘルプ、情報、アップデート](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* ワークショップ

+ [*W.1* クイックスタート](#workshop-quick-start)
+ [*W.2* キーフレームでフィルターをアニメーション化](#workshop-keyframes)
+ [*W.3* トランジションの調整](#workshop-transition)
+ [*W.4* 独自のプリセットを保存](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* クイックスタート

クリップに Vitascene フィルターを適用する手順です。例として Adobe Premiere Pro を使います。ほかのソフトでは、[*F*](#F) 章に記載の場所に項目があります。

> :exclamation: ワークショップでは Vitascene のウィンドウを使います。DaVinci Resolve ではエフェクト **Vitascene v6** を使ってください ([*F.4*](#F.4) を参照)。Wondershare Filmora ではプリセットをソフト上で直接選び、それ以上の調整はしません ([*F.6*](#F.6) を参照)。

> 1. ビデオエフェクト (**proDAD** フォルダー) からエフェクト **Vitascene** をタイムライン上のクリップにドラッグします。

> 2. クリップのエフェクト設定にあるボタンで Vitascene を開きます。

> 3. プリセット一覧の上部でグループを選びます (例: **Film Look**)。サムネイルをクリックすると、[*C* プレビュー](#C) にすぐエフェクトが表示されます。

![](./m/workshop-quickstart-2.png "プリセットを選ぶ")

> :bulb: プリセットの上の検索欄で、名前からエフェクトを探せます (例: 「Heart」)。

> 4. 必要に応じて明るさや強さなどを調整します ([*B* エフェクトの調整](#B) を参照)。

> 5. <kbd>F12</kbd> キーまたは **back to the editing program** ボタンで戻ります。このとき Vitascene は設定を自動的にクリップに保存します。

![](./m/workshop-quickstart-3.png "ビデオ編集ソフトに戻る")

後からエフェクトを変更するには、クリップのエフェクト設定から Vitascene を再度開きます。


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* キーフレームでフィルターをアニメーション化

エフェクトは全体を通して同じである必要はありません。キーフレームを使えば、たとえば徐々に現れるようにできます。例: 文字の背後で次第に強くなる光線 (**Rays**)。

> 1. クリップに Vitascene を適用し、グループ **Text/Logo + Rays** からプリセットを選びます ([*W.1*](#workshop-quick-start) を参照)。

> 2. タイムラインの下にある **Keyframes** をオンにします。

![](./m/workshop-keyframes-1.png "キーフレームをオンにする")

> 3. タイムカーソルを先頭に置きます。光線の強さのスライダーを低い値にドラッグします。Vitascene はそこに自動でキーフレームを作成します。

> 4. タイムカーソルを中央付近に置き、同じスライダーを高い値にドラッグします。2 つ目のキーフレームが作成されます。

![](./m/workshop-keyframes-2.png "タイムライン上の 2 つのキーフレーム")

> 5. エフェクトを再生します (<kbd>Space</kbd> キーまたは再生ボタン)。2 つのキーフレームの間で光線が徐々に強くなります。

> 6. <kbd>F12</kbd> でビデオ編集ソフトに戻ります。

> :bulb: キーフレームを削除するには、タイムカーソルをその位置に置いて <kbd>Del</kbd> を押します。詳しくは [*D.3*](#D.3) を参照してください。


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* トランジションの調整

> 1. ソフトのトランジションから **Vitascene** を 2 つのクリップの間にドラッグします ([*F*](#F) を参照)。

> 2. トランジションの設定から Vitascene を開きます。

> 3. **Transition Group** からグループ (例: **Shape Wipes**) を選び、プリセットをクリックします。

![](./m/workshop-transition-1.png "トランジションのプリセットを選ぶ")

> 4. プレビューでトランジションを再生します。タイムラインで、クリップ A がクリップ B に切り替わる様子を確認できます。

> 5. スライダーで光の色や境界のぼかしなどを変更します ([*B*](#B) を参照)。

> 6. <kbd>F12</kbd> でビデオ編集ソフトに戻ります。

> :exclamation: トランジションの長さはビデオ編集ソフトで決まります。Vitascene ではなく、ビデオ編集ソフト側で変更してください。


## <a name="workshop-own-preset"></a> *W.4* 独自のプリセットを保存

思いどおりに設定できたエフェクトは、独自のプリセットとして保存し、ほかのクリップでも再利用できます。

> 1. エフェクトをすべて設定します。

> 2. プリセット一覧に新しいプリセットとして保存し、名前を付けます。

> 3. ほかのクリップでは、同じ一覧からそのプリセットをクリック 1 回で適用できます。


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* ナビゲーション

![](./m/ui-a.png "ナビゲーション")

ウィンドウの左側で、作業する対象を選びます。ナビゲーションは次の 2 種類の表示を切り替えられます。

- **Navigation bar:** 通常の作業順に並んだページ。
- **Tree view:** 現在のエフェクトのすべての要素をツリー表示。

切り替えはナビゲーションの下部で行います。

+ [*A.1* 領域](#A.1)
+ [*A.2* 戻る・進む](#A.2)


## <a name="A.1"></a> *A.1* 領域

| 領域 | 用途 |
|---|---|
| **Filter Presets** | プリセットを選ぶ (トランジションではトランジションのプリセット) |
| **Video A** / **Video B** | エフェクトのソース。ビデオ編集ソフトではクリップの映像 |
| **Filter** | エフェクト本体のスライダー。[*B*](#B) を参照 |
| **Color Adjustment** | 明るさ、コントラスト、彩度、色相、ガンマ |
| **Preview** | 計算済みプレビューの作成。[*C.3*](#C.3) を参照 |
| **Export** | アニメーションまたは連番画像の書き出し。[*E.2*](#E.2) を参照 |
| **Settings** | [*E.3*](#E.3) を参照 |
| **Recently opened projects** | 以前のプロジェクトを開く |


## <a name="A.2"></a> *A.2* 戻る・進む

Web ブラウザーと同様に、**Back** と **Next** で直前に表示したページ間を移動できます。どちらも **Extras** メニューにあります。


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* エフェクトの調整

![](./m/ui-b.png "プリセットとスライダー")

上部にプリセット、その下に選択中のエフェクトのスライダーが表示されます。各プリセットは完成したエフェクトで、スライダーでそれを変更します。

+ [*B.1* プリセットを選ぶ](#B.1)
+ [*B.2* スライダーの操作](#B.2)
+ [*B.3* ソース: Video A と Video B](#B.3)
+ [*B.4* 色補正](#B.4)
+ [*B.5* エフェクトの一時停止](#B.5)


## <a name="B.1"></a> *B.1* プリセットを選ぶ

- 上部の一覧でグループを選びます (例: **Film Look**、**Sparkle**)。横の矢印で上位のグループに移動します。
- サムネイルをクリックするとプリセットが適用されます。選択中のプリセットには色付きの枠が付きます。
- 検索欄で名前からプリセットを探せます。
- 右上のボタンで一覧の表示方法 (大きいアイコン、小さいアイコン、リスト) を選びます。

> :bulb: プリセットの下には **Specialisation** スライダーがあります。ページを切り替えずに、選択中のプリセットの重要な設定をまとめて調整できます。


## <a name="B.2"></a> *B.2* スライダーの操作

![](./m/slider.png "最小値、初期値、最大値のボタンが付いたスライダー")

各設定にはスライダーのほか、3 つのボタンと数値欄があります。

- **スライダーをドラッグ:** 値を大まかに変更します。
- **左右のボタン:** よく使う最小値または最大値に移動します。
- **中央のボタン (例: 「0 %」や「neutral」):** 初期値に戻します。
- **数値欄:** 値を正確に入力します。横の小さな矢印で段階的に変更できます。

**Keyframes** がオンのときは、変更のたびに現在の時間位置にキーフレームが作成されます ([*D.3*](#D.3) を参照)。


## <a name="B.3"></a> *B.3* ソース: Video A と Video B

ビデオ編集ソフトでは、**Video A** はフィルターを適用したクリップです。トランジションでは **Video A** が 1 つ目、**Video B** が 2 つ目のクリップです。通常、ここで設定する必要はありません。

**Type of fill** では、映像の代わりに単色 (**single-colour**) や **Image / animation** を使うこともできます。たとえばロゴにエフェクトをかける場合に便利です。


## <a name="B.4"></a> *B.4* 色補正

**Brightness**、**Contrast**、**Saturation**、**Hue**、**Gamma** で結果を映像に合わせます。中央の **neutral** ボタンで各値をリセットできます。


## <a name="B.5"></a> *B.5* エフェクトの一時停止

プレビューの上にある **Suspend Effect** ボタンを押している間、エフェクトなしの映像が表示されます。適用前と適用後をすばやく比較できます。


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* プレビュー

![](./m/ui-c.png "プレビュー")

プレビューには現在の時間位置の結果が表示されます。上部には時間位置と選択中のプリセット名が表示されます。

+ [*C.1* 表示サイズ](#C.1)
+ [*C.2* 表示品質](#C.2)
+ [*C.3* 計算済みプレビュー](#C.3)


## <a name="C.1"></a> *C.1* 表示サイズ

ツールバーのパーセント欄 (例: **50%**) で表示サイズを決めます。<kbd>+</kbd> と <kbd>-</kbd> でも変更できます。


## <a name="C.2"></a> *C.2* 表示品質

**Display** メニューで **slow - fast**、**Medium**、**Good**、**high quality - final result** から選びます。品質を下げるとプレビューが滑らかになりますが、ビデオ編集ソフトでの最終結果には影響しません。


## <a name="C.3"></a> *C.3* 計算済みプレビュー

エフェクトが重くて滑らかに再生できない場合は、ナビゲーションの **Preview** でプレビュー用アニメーションを計算します。計算後はフルスピードで再生されます。


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* タイムラインとキーフレーム

![](./m/ui-d.png "再生とタイムライン")

+ [*D.1* 再生](#D.1)
+ [*D.2* タイムライン](#D.2)
+ [*D.3* キーフレーム](#D.3)


## <a name="D.1"></a> *D.1* 再生

中央のボタンで再生の開始と停止、外側の 2 つのボタンで先頭または末尾に移動します。その下の行には現在位置、実際のフレームレート、再生範囲が表示されます (例: 「Play: 1.43 (46 fps) 0.0 ～ 2.0」)。


## <a name="D.2"></a> *D.2* タイムライン

タイムラインはエフェクトの長さを表します。赤い縦線がタイムカーソルで、ドラッグして時間位置を選びます。両端の 2 つのマーカーで再生範囲を指定します。

> :exclamation: ビデオ編集ソフトでは、長さはクリップまたはトランジションで決まります。Vitascene では変更できません。


## <a name="D.3"></a> *D.3* キーフレーム

キーフレームを使うと、エフェクトを時間とともに変化させられます。

- **オンにする:** タイムラインの下の **Keyframes** チェックボックス。
- **設定する:** タイムカーソルを目的の位置に置き、設定を変更します。タイムライン上にひし形でキーフレームが表示されます。
- **変更する:** タイムカーソルをキーフレームに合わせ、設定を変更します。
- **削除する:** タイムカーソルをキーフレームに合わせ、<kbd>Del</kbd> を押します。

2 つのキーフレームの間の値は Vitascene が自動で計算するため、エフェクトは滑らかに変化します。**Keyframes** がオフのときは、変更が全体に適用されます。

ワークショップ [*W.2*](#workshop-keyframes) で具体例を順を追って説明しています。


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* プロジェクトと設定

![](./m/ui-e.png "メニューバーとツールバー")

+ [*E.1* プロジェクト](#E.1)
+ [*E.2* 書き出し](#E.2)
+ [*E.3* 設定](#E.3)
+ [*E.4* 元に戻す・やり直し](#E.4)


## <a name="E.1"></a> *E.1* プロジェクト

ビデオ編集ソフトでは、Vitascene は設定をクリップに保存します。独自のプロジェクトが必要になるのは、エフェクトを保管したり他の人に渡したりする場合だけです。コマンドは **File** メニューとツールバーにあります。

| コマンド | 機能 |
|---|---|
| **New project** | 空のエフェクトから開始 |
| **Open ...** | 保存した Vitascene プロジェクトを読み込む |
| **Save** / **Save as ...** | プロジェクトを保存 |
| **Append project ...** | 別のプロジェクトを末尾に追加 |
| **back to the editing program** | 保存してビデオ編集ソフトに戻る (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* 書き出し

**Export** では、エフェクトを **Animation** (動画ファイル) または **Single frames** (連番画像) として書き出します。たとえば背景として、ビデオ編集ソフトの外でエフェクトを使いたい場合に便利です。通常のプラグイン利用ではビデオ編集ソフトがレンダリングするため、書き出しは不要です。


## <a name="E.3"></a> *E.3* 設定

### <a name="E.3.1"></a> *E.3.1* 画像とアニメーションの検索パス

プロジェクトには、使用した画像やアニメーションそのものは含まれず、そのパスだけが保存されます。別のパソコンでプロジェクトを開くと、Vitascene は見つからないファイルをここに登録されたフォルダーから探します。**New** でフォルダーを追加し、**Remove** で削除します。

> :exclamation: サブフォルダーは検索されません。


## <a name="E.4"></a> *E.4* 元に戻す・やり直し

<kbd>Ctrl</kbd>+<kbd>Z</kbd> で直前の操作を元に戻し、**Edit** メニューの **Redo** でやり直します。


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* ビデオ編集ソフトでの Vitascene

Vitascene はどのビデオ編集ソフトでも同じ流れで使います。

1. Vitascene の **フィルター** をクリップに、または Vitascene の **トランジション** を 2 つのクリップの間に適用します。
2. エフェクト設定から Vitascene を開きます。
3. プリセットを選んで調整します。
4. <kbd>F12</kbd> で戻ります。設定はクリップに保存されます。

以下の各節で、それぞれの項目の場所を説明します。

+ [*F.1* Adobe Premiere Pro](#F.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X と Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* グラフィックカード](#F.8)

> :bulb: 対応するソフトのバージョンは、[ビデオ編集ソフト別プラグイン](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html) の一覧をご覧ください。

手順はどのソフトでも同じです。異なるのはウィンドウやメニューの名称だけで、それぞれの表に記載しています。

**フィルターとして**

![](./m/f-filter.png "フィルターとしての Vitascene")

1. ソフトのエフェクトウィンドウでグループを開きます (表の **場所**)。
2. **Vitascene** をクリップにドラッグします (**適用**)。
3. エフェクト設定で Vitascene のウィンドウを開きます (**開く**)。

**トランジションとして**

![](./m/f-transition.png "トランジションとしての Vitascene")

1. エフェクトウィンドウでトランジションのグループを開きます。
2. **Vitascene** を 2 つのクリップの間にドラッグします。
3. トランジションの設定で Vitascene のウィンドウを開きます。

> :exclamation: DaVinci Resolve では、手順 2 で **Open FX** › **proDAD** の **Vitascene v6** を選びます ([*F.4*](#F.4) を参照)。Wondershare Filmora では手順 3 はありません。各プリセットが個別のエフェクトになっています ([*F.6*](#F.6) を参照)。

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


## <a name="F.1"></a> *F.1* Adobe Premiere Pro

製品情報: [Adobe 用 proDAD](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

| | フィルター | トランジション |
|---|---|---|
| 場所 | **Effects** › **Video Effects** › **proDAD** | **Effects** › **Video Transitions** › **proDAD** |
| 適用 | クリップにドラッグ | 2 つのクリップの間にドラッグ |
| 開く | **Effect Controls** › Vitascene › **Setup** | トランジションをクリック › **Effect Controls** › **Custom** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

製品情報: [EDIUS 用 proDAD](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | フィルター | トランジション |
|---|---|---|
| 場所 | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| 適用 | クリップにドラッグ | 2 つのクリップの間にドラッグ |
| 開く | **Information palette** の項目をダブルクリック | **Information palette** の項目をダブルクリック |


Vitascene での変更は、EDIUS のプレビューにもすぐ反映されます。


## <a name="F.3"></a> *F.3* MAGIX Video Pro X と Video deluxe

製品情報: [MAGIX 用 proDAD](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | フィルター | トランジション |
|---|---|---|
| 場所 | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| 適用 | クリップを選択し、**Vitascene** をクリック | 重なった 2 つのクリップのトランジション部分にドラッグ |
| 開く | すぐに起動 | トランジションを右クリック › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

製品情報: [DaVinci Resolve 用 proDAD](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

Resolve ではエフェクト **Vitascene v6** を使います。**Edit...** で Vitascene のウィンドウが開き、そこでプリセットを選んで調整します。

| | フィルター | トランジション |
|---|---|---|
| 場所 | **Edit** ページ › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | **Edit** ページ › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| 適用 | クリップにドラッグ | 2 つのクリップの編集点にドラッグ (トランジション用の素材が残るよう、先にクリップを短くする) |
| 開く | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | トランジションをクリック › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

プリセットを選ぶまで、Resolve にはチェッカー模様が表示されます。Resolve に戻るには、<kbd>F12</kbd> を押すか、Vitascene のウィンドウを閉じて確認メッセージに **Yes** と答えます。

> :bulb: **Vitascene Instant-FX:** 別のセットアップで、Vitascene を既製エフェクト集として追加インストールできます。その場合、各プリセットは **Vitascene Film Look FX / Film Look** のような 51 のグループに分かれ、「-- Vitascene」の付いた個別の項目として表示されます。これらのエフェクトはそのまま適用するもので、**Edit...** ボタンはありません。
>
> 両方をインストールしている場合も、調整可能な Vitascene は常に **Open FX** › **proDAD** › **Vitascene v6** にあります。「Vitascene」で始まるグループは Instant-FX のものです。製品情報: [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

製品情報: [VEGAS Pro 用 proDAD](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | フィルター | トランジション |
|---|---|---|
| 場所 | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| 適用 | クリップにドラッグ | 重なった 2 つのクリップの間にドラッグ |
| プリセットの選択 | **Video Event FX** ウィンドウのプリセット一覧から | トランジションのウィンドウのプリセット一覧から |


グループごとに 1 つの項目があります (例: **Vitascene Film Look**)。グループ内の各プリセットは、VEGAS のプリセットとして選びます。


## <a name="F.6"></a> *F.6* Wondershare Filmora

各プリセットは、エフェクトパックとグループごとに整理された個別のエフェクトとして表示されます。ここでもプリセットはそのまま適用し、Vitascene のウィンドウは開きません。

| | フィルター | トランジション |
|---|---|---|
| 場所 | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| 適用 | クリップにドラッグ | 2 つのクリップの間にドラッグ |


> :exclamation: グラフィックカードで高速に処理するには、Filmora で **Use GPU** をオンにする必要があります。


## <a name="F.7"></a> *F.7* Pinnacle Studio

製品情報: [Pinnacle 用 proDAD](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | フィルター | トランジション |
|---|---|---|
| 場所 | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| 適用 | クリップにドラッグ | クリップの末尾にドラッグ |
| 開く | クリップ内のマゼンタの線をダブルクリック › **Edit** | トランジションを右クリック › **Transition effects** › **Edit** › **Edit** |


Vitascene から戻ったら、Studio のダイアログを **OK** で確定します。


## <a name="F.8"></a> *F.8* グラフィックカード

Vitascene は常にグラフィックカードで演算します。さらに映像をソフトとグラフィックカード上で直接受け渡すかどうかは、ソフトとその設定によって異なります。

| ビデオ編集ソフト | 高速な経路 |
|---|---|
| Adobe Premiere Pro | レンダラー **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | GPU 処理 **CUDA** または **OpenCL** |
| MAGIX | 自動 |
| Wondershare Filmora | **Use GPU** をオン |
| VEGAS Pro、EDIUS、Pinnacle Studio | メインメモリ経由で受け渡し |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* ヘルプ、情報、アップデート

**Help** メニューには次の項目があります。

| コマンド | 機能 |
|---|---|
| **Manual ...** | このマニュアルを開く (<kbd>F1</kbd>) |
| **About Vitascene ...** | バージョンとライセンスを表示 |
| **Activate...** / **Import licence file ...** | Vitascene のロックを解除 |
| **Service update ...** | 新しいバージョンを確認 |
| **In case of problems, please send us an E-mail...** | サポートへの問い合わせを準備 |
| **Open Vitascene homepage...** | ヒント、FAQ、ニュース |

インターネット:

- よくある質問: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- マニュアルとチュートリアル: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- サポートへのお問い合わせ: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* ショートカットキー

| キー | 機能 | 参照 |
|:---|:---|:---|
| <kbd>F12</kbd> | 保存してビデオ編集ソフトに戻る | [*F*](#F) |
| <kbd>F1</kbd> | マニュアルを開く | [*G*](#G) |
| <kbd>Space</kbd> | 再生の開始・停止 | [*D.1*](#D.1) |
| <kbd>Del</kbd> | タイムカーソル位置のキーフレームを削除 | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | プレビューの拡大・縮小 | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | 元に戻す | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | プロジェクトを保存 | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | プロジェクトを開く | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | 終了 | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* エフェクトパック

Vitascene 6 には、20 のエフェクトパックに 1,972 のプリセット (フィルター 294、トランジション 1,678) が含まれています。

### フィルター

| パック | プリセット数 | 内容 |
|---|---:|---|
| Film Look FX | 63 | シネマルック、極端なルック、古いフィルム |
| Art Look FX | 43 | 色付きのフィルムルック、アート系・コントラスト系ルック |
| Defocus/Blur FX | 15 | ぼかしとボケ |
| Photo Frame FX | 36 | フォトフレーム、マスク、ピクチャーインピクチャー |
| Lights/Reflections FX | 44 | 光線、きらめき、星、スポットライト |
| Text/Logo FX | 74 | テキストやロゴ用の光線、光、影、オーラ、ベベル |
| View FX | 19 | ガラス、汚れ、ティルトシフト |

### トランジション

| パック | プリセット数 | 内容 |
|---|---:|---|
| Text | 48 | 文字効果付きトランジション |
| Only IN/OUT | 172 | フェードインまたはフェードアウト専用のエフェクト |
| Defocus and Blur | 25 | ぼかしとボケによる柔らかなトランジション |
| Glitch | 316 | デジタルノイズ |
| Seamless | 671 | 動きのあるシームレストランジション |
| Spectral | 153 | 色のスペクトルと光の屈折 |
| Ripples | 43 | 波紋と円 |
| Lights and Reflections | 68 | グリッター、きらめき、光、光線 |
| Glow | 37 | 光るワイプ |
| Fire and Ice | 33 | 焼け、霜、虹 |
| Misc | 31 | 図形、放射状、その他 |
| Classics | 24 | 定番のトランジション |
| Stripe | 57 | ストライプ、レンガ、エコー、扇、ページめくり、軌跡 |


<div style="page-break-after: always;"></div>

## *X.3* <a name="prodad"></a> proDAD について

proDAD は 1990 年から、映像エフェクトとビデオ編集のソフトウェアを開発しています。主な製品は Mercalli (手ぶれ補正)、Heroglyph (タイトル)、Vitascene (光と映像のエフェクト) です。製品はスタンドアロンでも、多くのビデオ編集ソフトのプラグインとしても動作します。

![proDAD Logo](./m/prodad.png "proDAD Logo")

### <a name="contact"></a> お問い合わせ

- メール: [support@prodad.com](mailto:support@prodad.com)
- 電話: +49 (0)7462 9459 0
- 住所: proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Germany
- Web サイト: [www.proDAD.com](https://www.prodad.com)
- お問い合わせフォーム: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> 著作権

Copyright proDAD GmbH. All rights reserved.

インストールすることにより、セットアップで表示される使用許諾契約に同意したものとみなされます。記載されているすべての製品名およびブランド名は、各所有者の商標です。本マニュアルは細心の注意を払って作成していますが、誤りが完全にないことを保証するものではありません。技術的および外観上の変更を予告なく行う場合があります。

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Germany * HRB 1077
