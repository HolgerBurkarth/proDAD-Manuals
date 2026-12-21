<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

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

Vitascene は、光と映像のエフェクトのためのソフトウェアです。単体のプログラムとして、また Adobe Premiere Pro、DaVinci Resolve、EDIUS、MAGIX、VEGAS Pro など多くのビデオ編集ソフトのプラグインとして動作します。Vitascene はクリップに **フィルター** として、または 2 つのクリップの間に **トランジション** として適用します。

約 2,000 種類のプリセットが用意されています。フィルムルック、ぼかしとボケ、光線とハイライト、アルファチャンネル付きのテキストやグラフィック用のエフェクト、そしてワイプ、ズーム、ディストーションから 300 種類以上のグリッチエフェクトまで、数百種類のトランジションがあります。明るさ、コントラスト、色を調整し、キーフレームで時間とともに変化させることができます。Vitascene はグラフィックカードで処理し、最大 8K の高解像度でもプレビューをリアルタイムで表示します。

使い方は簡単です。プリセットを選び、必要に応じて調整すれば完成です。

製品ページ: [https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Vitascene 6 の製品ページができたらリンクを変更する。導入文は V5 PRO ページに基づく (2026-12-18 時点)。 -->

---

**ソフトウェア開発者:** Holger Burkarth<br>
**マニュアル著者:** Holger Burkarth。このドキュメントは AI を活用して作成しました。<br>
**Holger Burkarth のオンライン情報:** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: Holger の LinkedIn リンクを追加する。 -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> 目次

+ [*p.2* proDAD について](#prodad)
+ [*p.3* お問い合わせと法的情報](#contact)
+ [*p.4* Vitascene 6 の新機能](#new-features)
+ [*p.5* 動作環境](#system-requirements)
+ [*p.6* インストール](#installation)
+ [*p.7* アクティベーションとライセンス](#activation)
+ [*p.8* メイン画面](#MainUI)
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


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> proDAD について

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD は、高品質なビデオおよび画像編集ソフトウェアの開発・販売を専門とするドイツの企業です。1990 年の創業以来、ビデオ編集向けの革新的なソリューションを提供する企業としての地位を確立しています。

proDAD は、デジタル画像・ビデオ技術の経験と自社のソフトウェア開発を組み合わせています。製品は、ビデオや画像を最適化、編集、デザインするためのツールを提供します。エフェクト、フィルター、手ぶれ補正などです。操作が簡単で、高いパフォーマンスと優れた品質を備え、初心者からプロまで幅広く利用できます。

重点分野のひとつはビデオの手ぶれ補正です。proDAD は、揺れを効果的に抑え、安定したプロ品質の映像を実現する複数の特許技術を開発しました。この技術は、映画、テレビ、スポーツの分野で多くのプロに使われています。

proDAD は主要なビデオ編集ソフトメーカーと緊密に協力しています。製品は単体のプログラムとして提供されるほか、既存のビデオ編集ソフトにプラグインとしてシームレスに組み込むこともできます。世界中のビデオエディター、映像制作者、YouTuber などのクリエイターが、印象的なビデオを制作するために使用しています。


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> お問い合わせと法的情報

### お問い合わせ情報

proDAD では、プログラムに関するご質問にお答えします。

- **メール:** [support@prodad.com](mailto:support@prodad.com)
- **電話:** +49 (0)7462 9459 0
- **郵送先:** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Germany
- **ホームページ:** [www.proDAD.com](https://www.prodad.com)
- **お問い合わせフォーム:** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> ライセンスおよび著作権情報

**Vitascene** は、proDAD GmbH が開発・販売するプロプライエタリソフトウェア製品です。Copyright © 2027 proDAD GmbH. All rights reserved. ソフトウェアの使用は proDAD GmbH のライセンス条件に従います。記載されているすべての製品名およびブランドは、それぞれの所有者の商標です。

### ライセンス契約

- **インストール:** ソフトウェアをインストールすることにより、著作権条項、ライセンス契約、およびライセンス手続きに同意したものとみなされます。
- **使用:** proDAD GmbH は、本製品をその意図された目的で 1 台のコンピューター上で使用する権利を付与します。
- **責任:** いかなる請求に対する責任の範囲も、製品の交換または購入価格に限定されます。proDAD GmbH およびそのライセンサーは、本製品を使用できないことから生じる損害について責任を負いません。
- **ドキュメント:** マニュアルは細心の注意を払って作成されていますが、proDAD は誤った記述や情報の結果について責任を負いません。技術的および外観上の変更を行う場合があります。

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Germany * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Vitascene 6 の新機能

Vitascene 5 からの変更点は、主に内部の仕組みにあります。

- **グラフィックカードでより高速に:** Vitascene は Direct3D 11 で演算するようになりました。ビデオ編集ソフトが対応している場合、映像をグラフィックカード上で直接受け渡します (例: Adobe Premiere Pro の CUDA、DaVinci Resolve の OpenCL または CUDA)。これによりプレビューと書き出しが大幅に速くなります。
- **より高い色深度:** Premiere Pro、DaVinci Resolve、VEGAS Pro では、32 ビット浮動小数点でも映像を処理します。
- **新しいビデオ編集ソフト:** Wondershare Filmora と、主要ソフトの最新バージョンにも対応しました ([*F* ビデオ編集ソフトでの Vitascene](#F) を参照)。
- **Premiere Pro で直接使えるプリセット:** 1,972 種類すべてのプリセットが、Premiere Pro の Effects パネルの **Presets** › **Vitascene** に、それぞれプレビュー画像付きで用意されています ([*F.1.1*](#F.1.1) を参照)。
- **新しい画面:** 落ち着いたダークデザイン、新しいアイコン、プリセット検索。

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.5* <a name="system-requirements"></a> 動作環境

- Windows 10 または 11 (64 ビット)
- Direct3D 11 対応グラフィックカード
- 対応ビデオ編集ソフトのいずれか ([*F*](#F) を参照)

最新情報は製品ページをご覧ください: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

## *p.6* <a name="installation"></a> インストール

セットアップは Vitascene をインストールし、見つかったすべてのビデオ編集ソフトにプラグインを設定します。その後、ビデオ編集ソフトを再起動すると、Vitascene のエフェクトが認識されます。

- デモ版: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- 旧バージョンからのアップグレード: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> アクティベーションとライセンス

### <a name="activation-steps"></a> Vitascene のアクティベーション

購入後、アクティベーションコード (シリアル番号) が届きます。電子配送の場合はメールで届きます。Vitascene のロックを解除する手順:

> 1. Vitascene を、単体のプログラムとして、またはビデオ編集ソフトからプラグインとして起動します。

> 2. **ヘルプ** メニューで **アクティベート...** を選びます。

![アクティベート コマンドのあるヘルプ メニュー](./m/activate-menu.png)

> 3. アクティベーションコードを入力し、**アクティベート** をクリックします。

> :exclamation: アクティベーションにはインターネット接続が必要です。失敗した場合は、コードとセキュリティ設定 (ファイアウォールなど) を確認して、もう一度試してください。

1 つのアクティベーションコードで、単体のプログラムとすべてのプラグインが使えます。コードは 1 台のコンピューターで有効です。Vitascene を別のコンピューターに移す場合は、カスタマーアカウントでアクティベーションをリセットし (下記参照)、新しいコンピューターで同じコードを使ってアクティベートします。

### <a name="account"></a> prodad.com のカスタマーアカウント

[www.prodad.com](https://www.prodad.com) で、購入時と同じメールアドレスを使ってカスタマーアカウントを作成します。確認メールのリンクからアカウントを確認してください。その後、右上の **マイアカウント** › **購入履歴** に次の項目が表示されます。

- 購入したすべての製品とそのアクティベーションコード
- 各コードの横にある **アクティベーションをリセット** ボタン。これでコードが再び使えるようになります。新しいコンピューターや再セットアップしたコンピューターに使います。

- アカウントの作成と確認: [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- アクティベーションを自分でリセット: [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- コードを紛失した場合: [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

サポートからライセンスファイルを受け取った場合は、**ヘルプ** › **ライセンス ファイルをインポート** で読み込みます。

<!-- TODO: 6.0 のアクティベーション画面を確認する。 -->

### <a name="demo-mode"></a> デモ版の見分け方

アクティベーションしていない場合、Vitascene はデモ版として動作します。すべてのエフェクトを試せますが、ビデオ編集ソフトでの結果にはウォーターマークが入ります。デモ版は次の点で見分けられます。

- **タイトルバー:** プログラム名の後に **[ 未登録 ]** と表示されます。
- **情報ウィンドウ:** **ヘルプ** › **バージョン情報** に、ライセンス所有者の名前の代わりに **プログラムがまだ登録されていません!** と表示されます。
- プレビューと書き出したビデオに **ウォーターマーク** が入ります。

アクティベーション後、これらの表示は消えます。

### <a name="licenses"></a> ライセンス: Full と LE

| | Full | LE |
|---|---|---|
| プリセット | 全 1,972 種類 (フィルター 294、トランジション 1,678) | 一部 (Vitascene 5: 320 種類以上) |
| 単体のプログラムとプラグイン | あり | あり |
| DaVinci Resolve: 専用ウィンドウ付きの Vitascene、プリセットを調整可能 | あり | なし |

価格と正確な内容は [製品ページ](https://www.prodad.com/VitaScene-V5-PRO-103685.html) をご覧ください。購入したライセンスとコードは [カスタマーアカウント](#account) で確認できます。

### <a name="vitascene-ofx"></a> Vitascene と Vitascene OFX

Vitascene (Full と LE) とは別に、DaVinci Resolve と VEGAS Pro 向けの独立した製品 **Vitascene OFX** があります。別途購入してインストールします。

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| 内容 | Vitascene ウィンドウを開く 1 つのエフェクト。そこでプリセットを選んで調整します | すべてのプリセットが、ビデオ編集ソフト内の個別の完成エフェクト (Resolve では 51 グループ) |
| 調整 | プリセットを自由に調整可能、キーフレーム対応 | ビデオ編集ソフトの設定のみ、Vitascene ウィンドウなし |
| 単体のプログラム | あり | なし |
| ビデオ編集ソフト | [*F*](#F) 章のすべて | DaVinci Resolve、VEGAS Pro |
| 製品ページ | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

このマニュアルは Vitascene について説明しています。Vitascene OFX の完成エフェクト (「Instant-FX」とも呼ばれます) は含まれません。


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> メイン画面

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

> :bulb: Premiere Pro ではさらに早く使えます。**Presets** › **Vitascene** からプリセットを直接クリップにドラッグしてください ([*F.1.1*](#F.1.1) を参照)。

> 1. ビデオエフェクト (**proDAD** フォルダー) からエフェクト **Vitascene** をタイムライン上のクリップにドラッグします。

> 2. クリップのエフェクト設定にあるボタンで Vitascene を開きます。

> 3. プリセット一覧の上部でグループを選びます (例: **Film Look**)。サムネイルをクリックすると、[*C* プレビュー](#C) にすぐエフェクトが表示されます。

![](./m/workshop-quickstart-2.png "プリセットを選ぶ")

> :bulb: プリセットの上の検索欄で、名前からエフェクトを探せます (例: 「Heart」)。

> 4. 必要に応じて明るさや強さなどを調整します ([*B* エフェクトの調整](#B) を参照)。

> 5. <kbd>F12</kbd> キーまたは **編集プログラムへ戻る** ボタンで戻ります。このとき Vitascene は設定を自動的にクリップに保存します。

![](./m/workshop-quickstart-3.png "ビデオ編集ソフトに戻る")

後からエフェクトを変更するには、クリップのエフェクト設定から Vitascene を再度開きます。


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* キーフレームでフィルターをアニメーション化

エフェクトは全体を通して同じである必要はありません。キーフレームを使えば、たとえば徐々に現れるようにできます。例: 文字の背後で次第に強くなる光線 (**Rays**)。

> 1. クリップに Vitascene を適用し、グループ **Text/Logo + Rays** からプリセットを選びます ([*W.1*](#workshop-quick-start) を参照)。

> 2. タイムラインの下にある **キーフレーム** をオンにします。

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

- **ナビゲーション バー:** 通常の作業順に並んだページ。
- **ツリー表示:** 現在のエフェクトのすべての要素をツリー表示。

切り替えはナビゲーションの下部で行います。

+ [*A.1* 領域](#A.1)
+ [*A.2* 戻る・進む](#A.2)


## <a name="A.1"></a> *A.1* 領域

| 領域 | 用途 |
|---|---|
| **フィルター-プリセット** | プリセットを選ぶ (トランジションではトランジションのプリセット) |
| **ビデオ A** / **ビデオ B** | エフェクトのソース。ビデオ編集ソフトではクリップの映像 |
| **フィルター** | エフェクト本体のスライダー。[*B*](#B) を参照 |
| **色調整** | 明るさ、コントラスト、彩度、色相、ガンマ |
| **プレビュー** | 計算済みプレビューの作成。[*C.3*](#C.3) を参照 |
| **出力** | アニメーションまたは連番画像の書き出し。[*E.2*](#E.2) を参照 |
| **設定** | [*E.3*](#E.3) を参照 |
| **最後に開いたプロジェクト** | 以前のプロジェクトを開く |


## <a name="A.2"></a> *A.2* 戻る・進む

Web ブラウザーと同様に、**戻る** と **次へ** で直前に表示したページ間を移動できます。どちらも **ツール** メニューにあります。


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* エフェクトの調整

![](./m/ui-b.png "プリセットとスライダー")

上部にプリセット、その下に選択中のエフェクトのスライダーが表示されます。各プリセットは完成したエフェクトで、スライダーでそれを変更します。

+ [*B.1* プリセットを選ぶ](#B.1)
+ [*B.2* スライダーの操作](#B.2)
+ [*B.3* ソース: ビデオ A と ビデオ B](#B.3)
+ [*B.4* 色補正](#B.4)
+ [*B.5* エフェクトの一時停止](#B.5)


## <a name="B.1"></a> *B.1* プリセットを選ぶ

- 上部の一覧でグループを選びます (例: **Film Look**、**Sparkle**)。横の矢印で上位のグループに移動します。
- サムネイルをクリックするとプリセットが適用されます。選択中のプリセットには色付きの枠が付きます。
- 検索欄で名前からプリセットを探せます。
- 右上のボタンで一覧の表示方法 (大きいアイコン、小さいアイコン、リスト) を選びます。

> :bulb: プリセットの下には **特殊化** スライダーがあります。ページを切り替えずに、選択中のプリセットの重要な設定をまとめて調整できます。


## <a name="B.2"></a> *B.2* スライダーの操作

![](./m/slider.png "最小値、初期値、最大値のボタンが付いたスライダー")

各設定にはスライダーのほか、3 つのボタンと数値欄があります。

- **スライダーをドラッグ:** 値を大まかに変更します。
- **左右のボタン:** よく使う最小値または最大値に移動します。
- **中央のボタン (例: 「0 %」や「ニュートラル」):** 初期値に戻します。
- **数値欄:** 値を正確に入力します。横の小さな矢印で段階的に変更できます。

**キーフレーム** がオンのときは、変更のたびに現在の時間位置にキーフレームが作成されます ([*D.3*](#D.3) を参照)。


## <a name="B.3"></a> *B.3* ソース: ビデオ A と ビデオ B

ビデオ編集ソフトでは、**ビデオ A** はフィルターを適用したクリップです。トランジションでは **ビデオ A** が 1 つ目、**ビデオ B** が 2 つ目のクリップです。通常、ここで設定する必要はありません。

**塗り潰しの種類** では、映像の代わりに単色 (**単色**) や **画像 / アニメーション** を使うこともできます。たとえばロゴにエフェクトをかける場合に便利です。


## <a name="B.4"></a> *B.4* 色補正

**明度**、**コントラスト**、**彩度**、**色相**、**ガンマ** で結果を映像に合わせます。中央の **ニュートラル** ボタンで各値をリセットできます。


## <a name="B.5"></a> *B.5* エフェクトの一時停止

プレビューの上にある **効果を一時停止** ボタンを押している間、エフェクトなしの映像が表示されます。適用前と適用後をすばやく比較できます。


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

**表示** メニューで **低 – 高**、**中**、**良い**、**高品質 – 最終結果** から選びます。品質を下げるとプレビューが滑らかになりますが、ビデオ編集ソフトでの最終結果には影響しません。


## <a name="C.3"></a> *C.3* 計算済みプレビュー

エフェクトが重くて滑らかに再生できない場合は、ナビゲーションの **プレビュー** でプレビュー用アニメーションを計算します。計算後はフルスピードで再生されます。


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

- **オンにする:** タイムラインの下の **キーフレーム** チェックボックス。
- **設定する:** タイムカーソルを目的の位置に置き、設定を変更します。タイムライン上にひし形でキーフレームが表示されます。
- **変更する:** タイムカーソルをキーフレームに合わせ、設定を変更します。
- **削除する:** タイムカーソルをキーフレームに合わせ、<kbd>Del</kbd> を押します。

2 つのキーフレームの間の値は Vitascene が自動で計算するため、エフェクトは滑らかに変化します。**キーフレーム** がオフのときは、変更が全体に適用されます。

ワークショップ [*W.2*](#workshop-keyframes) で具体例を順を追って説明しています。


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* プロジェクトと設定

![](./m/ui-e.png "メニューバーとツールバー")

+ [*E.1* プロジェクト](#E.1)
+ [*E.2* 書き出し](#E.2)
+ [*E.3* 設定](#E.3)
+ [*E.4* 元に戻す・やり直し](#E.4)


## <a name="E.1"></a> *E.1* プロジェクト

ビデオ編集ソフトでは、Vitascene は設定をクリップに保存します。独自のプロジェクトが必要になるのは、エフェクトを保管したり他の人に渡したりする場合だけです。コマンドは **ファイル** メニューとツールバーにあります。

| コマンド | 機能 |
|---|---|
| **新規プロジェクト** | 空のエフェクトから開始 |
| **開く ...** | 保存した Vitascene プロジェクトを読み込む |
| **保存** / **名前を付けて保存 ...** | プロジェクトを保存 |
| **プロジェクトを追加 ...** | 別のプロジェクトを末尾に追加 |
| **編集プログラムへ戻る** | 保存してビデオ編集ソフトに戻る (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* 書き出し

**出力** では、エフェクトを **アニメーション** (動画ファイル) または **シングル フレーム** (連番画像) として書き出します。たとえば背景として、ビデオ編集ソフトの外でエフェクトを使いたい場合に便利です。通常のプラグイン利用ではビデオ編集ソフトがレンダリングするため、書き出しは不要です。


## <a name="E.3"></a> *E.3* 設定

### <a name="E.3.1"></a> *E.3.1* 画像とアニメーションの検索パス

プロジェクトには、使用した画像やアニメーションそのものは含まれず、そのパスだけが保存されます。別のパソコンでプロジェクトを開くと、Vitascene は見つからないファイルをここに登録されたフォルダーから探します。**新規** でフォルダーを追加し、**除去** で削除します。

> :exclamation: サブフォルダーは検索されません。


## <a name="E.4"></a> *E.4* 元に戻す・やり直し

<kbd>Ctrl</kbd>+<kbd>Z</kbd> で直前の操作を元に戻し、**編集** メニューの **やり直し** でやり直します。


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* ビデオ編集ソフトでの Vitascene

Vitascene はどのビデオ編集ソフトでも同じ流れで使います。

1. Vitascene の **フィルター** をクリップに、または Vitascene の **トランジション** を 2 つのクリップの間に適用します。
2. エフェクト設定から Vitascene を開きます。
3. プリセットを選んで調整します。
4. <kbd>F12</kbd> で戻ります。設定はクリップに保存されます。

以下の各節で、それぞれの項目の場所を説明します。

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Effects パネルのプリセット](#F.1.1)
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


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

製品情報: [Adobe 用 proDAD](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Effects パネルのプリセット

Premiere Pro では、すべての Vitascene プリセットが **Effects** パネルの **Presets** › **Vitascene** に、それぞれプレビュー画像付きで表示されます。プリセットの効果をすぐに確認でき、ドラッグ 1 回でクリップに適用できます。Vitascene ウィンドウを開く必要はありません。

**フィルタープリセット**

![](./m/f-premiere-presets-filter.png "Premiere Pro のフィルタープリセット")

1. **Effects** パネルで **Presets** › **Vitascene** フォルダーを開きます。
2. **Filters** の下のグループを開きます (例: **Film Look**)。
3. プリセットをクリップにドラッグします。

<div style="page-break-after: always;"></div>

**トランジションプリセット**

![](./m/f-premiere-presets-transition.png "Premiere Pro のトランジションプリセット")

1. **Effects** パネルで **Presets** › **Vitascene** フォルダーを開きます。
2. **Transitions** の下のグループを開きます (例: **Glow Wipes**)。
3. プリセットを 2 つのクリップの間の編集点にドラッグします。

フォルダーは Vitascene ウィンドウのグループに対応しています。フィルタープリセットはエフェクト **Vitascene** を、トランジションプリセットはトランジション **Vitascene Transition** を追加します。トランジションでは、グループとプリセットを **Effect Controls** で直接切り替えることもできます。その後 Vitascene ウィンドウを開くと ([*F.1.2*](#F.1.2) を参照)、選んだプリセットがすでに選択された状態になっていて、そのまま調整できます。

> :bulb: **Effects** パネル上部の検索フィールドで、プリセットを名前から探すこともできます (例: 「Glow Wipe」)。

### <a name="F.1.2"></a> *F.1.2* Vitascene エフェクトの適用と表示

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

Resolve では、Vitascene のエフェクトの名前は **Vitascene v6** です。これはコンテナーです。**Edit...** ボタンで Vitascene ウィンドウを開き、そこでプリセットを選んで調整します。

| | フィルター | トランジション |
|---|---|---|
| 場所 | **Edit** ページ › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | **Edit** ページ › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| 適用 | クリップにドラッグ | 2 つのクリップの編集点にドラッグ (トランジション用の素材が残るよう、先にクリップを短くする) |
| 開く | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | トランジションをクリック › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

プリセットを選ぶまで、Resolve にはチェッカー模様が表示されます。Resolve に戻るには、<kbd>F12</kbd> を押すか、Vitascene のウィンドウを閉じて確認メッセージに **Yes** と答えます。

> :bulb: **Vitascene OFX は独立した製品です。** これもインストールしている場合、**Open FX** に名前が「Vitascene」で始まるグループが 51 個追加されます (例: **Vitascene Film Look FX / Film Look**)。その中では、各プリセットが「-- Vitascene」の付いた完成エフェクトで、Vitascene ウィンドウも **Edit...** もありません。これらのエフェクトは Vitascene Full や LE には含まれません ([Vitascene と Vitascene OFX](#vitascene-ofx) を参照)。
>
> 調整可能な Vitascene は、常に **Open FX** › **proDAD** › **Vitascene v6** にあります。製品ページ: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)、[Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html)、[DaVinci Resolve 用 proDAD](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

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

**ヘルプ** メニューには次の項目があります。

| コマンド | 機能 |
|---|---|
| **マニュアル ...** | このマニュアルを開く (<kbd>F1</kbd>) |
| **バージョン情報** | バージョンとライセンスを表示 |
| **アクティベート...** / **ライセンス ファイルをインポート** | Vitascene のロックを解除 |
| **サービスのアップデート** | 新しいバージョンを確認 |
| **問題が発生した場合は、電子メールでお問い合わせください ...** | サポートへの問い合わせを準備 |
| **Vitascene ホームページを開く...** | ヒント、FAQ、ニュース |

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
