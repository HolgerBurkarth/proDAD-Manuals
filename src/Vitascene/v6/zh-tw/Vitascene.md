<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-17 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (zh-tw). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/zh-tw.json).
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

![](./m/splash.png "proDAD Vitascene 6 啟動畫面")

Vitascene 是一套用於影片剪輯軟體的光效與畫面特效。Vitascene 可以作為 **濾鏡** 應用到片段上，也可以作為 **轉場** 放在兩個片段之間。軟體提供近 2,000 個現成的預設：從電影風格、模糊和光線，到文字與標誌特效，以及數百種轉場。

使用方法很簡單：選擇預設，按需調整，完成。想要更進一步時，可以用幾個滑桿修改特效，或者用關鍵影格讓特效隨時間變化。

> 本文件由 Holger Burkarth 在 AI 的協助下編寫。

> :bulb: 在此版本中，Vitascene 和影片剪輯軟體介面中的名稱以英文給出。


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> 目錄

+ [*p.2* Vitascene 6 新功能](#new-features)
+ [*p.3* 系統要求](#system-requirements)
+ [*p.4* 安裝與啟用](#activation)
+ [*p.5* 主介面](#MainUI)
+ [*W* 實作教學](#workshops)
+ [*A* 導覽](#A)
+ [*B* 調整特效](#B)
+ [*C* 預覽](#C)
+ [*D* 時間軸與關鍵影格](#D)
+ [*E* 專案與設定](#E)
+ [*F* 在影片剪輯軟體中使用 Vitascene](#F)
+ [*G* 說明、資訊、更新](#G)
+ [*X.1* 快捷鍵](#short-cuts)
+ [*X.2* 特效包](#effect-packs)
+ [*X.3* 關於 proDAD、聯絡方式、版權](#prodad)


<div style="page-break-after: always;"></div>

## *p.2* <a name="new-features"></a> Vitascene 6 新功能

與 Vitascene 5 相比，變化主要在內部：

- **藉助顯示卡更快:** Vitascene 現在使用 Direct3D 11 進行計算。只要影片剪輯軟體支援，畫面就直接在顯示卡上交換（例如 Adobe Premiere Pro 中的 CUDA，DaVinci Resolve 中的 OpenCL 或 CUDA）。預覽和匯出因此明顯加快。
- **更高的色彩深度:** 在 Premiere Pro、DaVinci Resolve 和 VEGAS Pro 中，Vitascene 也能以 32 位浮點處理畫面。
- **新增影片剪輯軟體:** Vitascene 現在也支援 Wondershare Filmora 以及常用軟體的最新版本（參見 [*F* 在影片剪輯軟體中使用 Vitascene](#F)）。
- **全新介面:** 深色、更簡潔的設計，新圖示，以及預設搜尋。

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.3* <a name="system-requirements"></a> 系統要求

- Windows 10 或 11，64 位
- 支援 Direct3D 11 的顯示卡
- 一款受支援的影片剪輯軟體（參見 [*F*](#F)）

最新資訊請見產品頁面：[Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Link auf die Produktseite von Vitascene 6 umstellen. -->


## *p.4* <a name="activation"></a> 安裝與啟用

安裝程式會安裝 Vitascene，並為找到的所有影片剪輯軟體設定外掛。之後請重新啟動影片剪輯軟體，以便它找到 Vitascene 特效。

- 試用版：[https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- 從舊版本升級：[https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)

沒有許可證時，Vitascene 以試用模式執行：可以試用所有特效，但結果帶有水印。要解鎖，請在 **Help** 選單中選擇 **Activate...** 或 **Import licence file ...**（參見 [*G*](#G)）。


<div style="page-break-after: always;"></div>

# *p.5* <a name="MainUI"></a> 主介面

Vitascene 從影片剪輯軟體中以獨立視窗開啟。獨立版具有相同的介面。

![主視窗](./m/mainui.png "Vitascene 6 主視窗，標有區域 A 到 G")

+ [*A* 導覽](#A)：選擇 Vitascene 的區域和頁面
+ [*B* 調整特效](#B)：選擇預設並設定滑桿
+ [*C* 預覽](#C)：檢視結果
+ [*D* 時間軸與關鍵影格](#D)：播放、選擇時間點、隨時間變化
+ [*E* 專案與設定](#E)：選單列和工具列
+ [*F* 在影片剪輯軟體中使用 Vitascene](#F)：新增特效並返回
+ [*G* 說明、資訊、更新](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* 實作教學

+ [*W.1* 快速入門](#workshop-quick-start)
+ [*W.2* 用關鍵影格為濾鏡製作動畫](#workshop-keyframes)
+ [*W.3* 調整轉場](#workshop-transition)
+ [*W.4* 儲存自己的預設](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* 快速入門

下面介紹如何將 Vitascene 濾鏡應用到片段上。以 Adobe Premiere Pro 為例；在其他軟體中，相關項目位於第 [*F*](#F) 章所述的位置。

> :exclamation: 實作教學使用 Vitascene 視窗。在 DaVinci Resolve 中請使用特效 **Vitascene v6**（參見 [*F.4*](#F.4)）。在 Wondershare Filmora 中，預設直接在軟體中選擇，不再進一步調整（參見 [*F.6*](#F.6)）。

> 1. 將特效 **Vitascene** 從影片特效（**proDAD** 資料夾）拖曳到時間軸上的片段上。

> 2. 用片段特效設定中的按鈕開啟 Vitascene。

> 3. 在預設清單頂部選擇一個分組，例如 **Film Look**。按一下縮圖，特效立即顯示在 [*C* 預覽](#C) 中。

![](./m/workshop-quickstart-2.png "選擇預設")

> :bulb: 預設上方的搜尋欄位可以按名稱尋找特效，例如「Heart」。

> 4. 按需調整特效，例如亮度或強度（參見 [*B* 調整特效](#B)）。

> 5. 按 <kbd>F12</kbd> 或按一下 **back to the editing program** 按鈕返回。Vitascene 會自動將設定儲存到片段中。

![](./m/workshop-quickstart-3.png "返回影片剪輯軟體")

以後要修改特效時，從片段的特效設定中再次開啟 Vitascene 即可。


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* 用關鍵影格為濾鏡製作動畫

特效不必在整個時長內保持不變。使用關鍵影格，可以讓它例如慢慢出現。示例：文字後方逐漸增強的光線（**Rays**）。

> 1. 將 Vitascene 應用到片段，並從分組 **Text/Logo + Rays** 中選擇一個預設（參見 [*W.1*](#workshop-quick-start)）。

> 2. 在時間軸下方開啟 **Keyframes**。

![](./m/workshop-keyframes-1.png "開啟關鍵影格")

> 3. 將時間游標放在開頭。把光線強度滑桿拖曳到較低的值。Vitascene 會在該處自動建立一個關鍵影格。

> 4. 將時間游標放在大約中間位置，把同一個滑桿拖曳到較高的值。這樣就建立了第二個關鍵影格。

![](./m/workshop-keyframes-2.png "時間軸上的兩個關鍵影格")

> 5. 播放特效（<kbd>空白鍵</kbd> 或播放按鈕）。光線在兩個關鍵影格之間逐漸增強。

> 6. 按 <kbd>F12</kbd> 返回影片剪輯軟體。

> :bulb: 要刪除關鍵影格，將時間游標放在關鍵影格上並按 <kbd>Del</kbd>。詳見 [*D.3*](#D.3)。


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* 調整轉場

> 1. 從軟體的轉場中將 **Vitascene** 拖曳到兩個片段之間（參見 [*F*](#F)）。

> 2. 從轉場設定中開啟 Vitascene。

> 3. 在 **Transition Group** 中選擇一個分組，例如 **Shape Wipes**，然後按一下一個預設。

![](./m/workshop-transition-1.png "選擇轉場預設")

> 4. 在預覽中播放轉場。在時間軸上可以看到片段 A 如何過渡到片段 B。

> 5. 用滑桿修改例如光的顏色或邊緣的柔和度（參見 [*B*](#B)）。

> 6. 按 <kbd>F12</kbd> 返回影片剪輯軟體。

> :exclamation: 轉場的長度由影片剪輯軟體決定。請在影片剪輯軟體中修改，而不是在 Vitascene 中。


## <a name="workshop-own-preset"></a> *W.4* 儲存自己的預設

當特效調整到滿意時，可以將其儲存為自己的預設，在其他片段中再次使用。

> 1. 完整設定特效。

> 2. 在預設清單中將其儲存為新預設並命名。

> 3. 在其他片段中，可在同一清單中找到該預設，按一下一次即可應用。


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* 導覽

![](./m/ui-a.png "導覽")

在視窗左側選擇要處理的內容。導覽可以以兩種方式顯示 Vitascene：

- **Navigation bar:** 按通常工作順序排列的頁面。
- **Tree view:** 以樹形顯示目前特效的所有組成部分。

在導覽底部進行切換。

+ [*A.1* 區域](#A.1)
+ [*A.2* 後退與前進](#A.2)


## <a name="A.1"></a> *A.1* 區域

| 區域 | 用途 |
|---|---|
| **Filter Presets** | 選擇預設（在轉場中為轉場預設） |
| **Video A** / **Video B** | 特效的來源；在影片剪輯軟體中為片段的影片 |
| **Filter** | 特效本身的滑桿，參見 [*B*](#B) |
| **Color Adjustment** | 亮度、對比度、飽和度、色調、伽瑪 |
| **Preview** | 生成計算好的預覽，參見 [*C.3*](#C.3) |
| **Export** | 輸出動畫或單幀影像，參見 [*E.2*](#E.2) |
| **Settings** | 參見 [*E.3*](#E.3) |
| **Recently opened projects** | 開啟以前的專案 |


## <a name="A.2"></a> *A.2* 後退與前進

與網頁瀏覽器一樣，用 **Back** 和 **Next** 在最近訪問的頁面之間跳轉。兩個命令都在 **Extras** 選單中。


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* 調整特效

![](./m/ui-b.png "預設與滑桿")

上方是預設，下方是所選特效的滑桿。每個預設都是一個完整的特效，滑桿用於修改它。

+ [*B.1* 選擇預設](#B.1)
+ [*B.2* 使用滑桿](#B.2)
+ [*B.3* 來源：Video A 和 Video B](#B.3)
+ [*B.4* 色彩校正](#B.4)
+ [*B.5* 暫停特效](#B.5)


## <a name="B.1"></a> *B.1* 選擇預設

- 用上方的清單選擇分組，例如 **Film Look** 或 **Sparkle**。旁邊的箭頭可返回上一級分組。
- 按一下縮圖即可應用預設。所選預設帶有彩色邊框。
- 搜尋欄位可按名稱尋找預設。
- 右上角的按鈕用於選擇清單的顯示方式（大圖示、小圖示、清單）。

> :bulb: 預設下方有 **Specialisation** 滑桿。它彙集了所選預設最重要的調節項，無需切換頁面。


## <a name="B.2"></a> *B.2* 使用滑桿

![](./m/slider.png "帶有最小值、初始值和最大值按鈕的滑桿")

除滑桿外，每個調節項還有三個按鈕和一個數值欄位：

- **拖曳滑桿:** 粗略修改數值。
- **左右按鈕:** 跳到常用的最小值或最大值。
- **中間按鈕（例如「0 %」或「neutral」）:** 恢復為初始值。
- **數值欄位:** 精確輸入數值；旁邊的小箭頭可逐步修改。

開啟 **Keyframes** 時，每次修改都會在目前時間點建立一個關鍵影格（參見 [*D.3*](#D.3)）。


## <a name="B.3"></a> *B.3* 來源：Video A 和 Video B

在影片剪輯軟體中，**Video A** 是應用了濾鏡的片段。在轉場中，**Video A** 是第一個片段，**Video B** 是第二個片段。通常無需在此設定。

在 **Type of fill** 中，可以用單色（**single-colour**）或 **Image / animation** 代替影片，例如為標誌新增特效。


## <a name="B.4"></a> *B.4* 色彩校正

用 **Brightness**、**Contrast**、**Saturation**、**Hue** 和 **Gamma** 使結果與影片相匹配。中間的 **neutral** 按鈕可重置各項數值。


## <a name="B.5"></a> *B.5* 暫停特效

按住預覽上方的 **Suspend Effect** 按鈕，即可檢視沒有特效的影片。這樣可以快速對比前後效果。


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* 預覽

![](./m/ui-c.png "預覽")

預覽顯示目前時間點的結果。上方顯示時間位置和所選預設的名稱。

+ [*C.1* 顯示大小](#C.1)
+ [*C.2* 顯示質量](#C.2)
+ [*C.3* 計算好的預覽](#C.3)


## <a name="C.1"></a> *C.1* 顯示大小

工具列中的百分比框（例如 **50%**）決定畫面的顯示大小。也可以用 <kbd>+</kbd> 和 <kbd>-</kbd> 修改大小。


## <a name="C.2"></a> *C.2* 顯示質量

在 **Display** 選單中可選擇 **slow - fast**、**Medium**、**Good** 和 **high quality - final result**。較低的質量可使預覽更流暢，但不影響影片剪輯軟體中的最終結果。


## <a name="C.3"></a> *C.3* 計算好的預覽

如果特效太複雜而無法流暢播放，可在導覽的 **Preview** 中計算預覽動畫。之後它會以全速播放。


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* 時間軸與關鍵影格

![](./m/ui-d.png "播放與時間軸")

+ [*D.1* 播放](#D.1)
+ [*D.2* 時間軸](#D.2)
+ [*D.3* 關鍵影格](#D.3)


## <a name="D.1"></a> *D.1* 播放

中間的按鈕開始和停止播放，外側兩個按鈕跳到開頭或結尾。下方一行顯示目前位置、實際幀率和播放範圍，例如「Play: 1.43 (46 fps) 0.0 至 2.0」。


## <a name="D.2"></a> *D.2* 時間軸

時間軸代表特效的長度。紅色豎線是時間游標，拖曳它可選擇時間點。兩端的兩個標記限定播放範圍。

> :exclamation: 在影片剪輯軟體中，長度由片段或轉場決定，無法在 Vitascene 中修改。


## <a name="D.3"></a> *D.3* 關鍵影格

使用關鍵影格可以讓特效隨時間變化。

- **開啟:** 時間軸下方的 **Keyframes** 核取方塊。
- **設定:** 將時間游標放到所需時間點，然後修改調節項。關鍵影格以菱形顯示在時間軸上。
- **修改:** 將時間游標放到關鍵影格上，然後調整調節項。
- **刪除:** 將時間游標放到關鍵影格上，然後按 <kbd>Del</kbd>。

兩個關鍵影格之間的數值由 Vitascene 自動計算，因此特效會平滑變化。關閉 **Keyframes** 時，每次修改都作用於整個時長。

實作教學 [*W.2*](#workshop-keyframes) 逐步演示了一個示例。


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* 專案與設定

![](./m/ui-e.png "選單列和工具列")

+ [*E.1* 專案](#E.1)
+ [*E.2* 匯出](#E.2)
+ [*E.3* 設定](#E.3)
+ [*E.4* 撤銷與重做](#E.4)


## <a name="E.1"></a> *E.1* 專案

在影片剪輯軟體中，Vitascene 將設定儲存在片段中。只有在想儲存或傳遞特效時，才需要單獨的專案。命令位於 **File** 選單和工具列中：

| 命令 | 作用 |
|---|---|
| **New project** | 從空白特效開始 |
| **Open ...** | 載入已儲存的 Vitascene 專案 |
| **Save** / **Save as ...** | 儲存專案 |
| **Append project ...** | 在末尾追加另一個專案 |
| **back to the editing program** | 儲存並返回影片剪輯軟體（<kbd>F12</kbd>） |


## <a name="E.2"></a> *E.2* 匯出

在 **Export** 中，可以將特效輸出為 **Animation**（影片檔案）或 **Single frames**（影像序列）。當需要在影片剪輯軟體之外使用特效時（例如作為背景）很有用。作為外掛正常使用時由影片剪輯軟體渲染，無需匯出。


## <a name="E.3"></a> *E.3* 設定

### <a name="E.3.1"></a> *E.3.1* 影像和動畫的搜尋路徑

專案中不包含所用的影像和動畫本身，只儲存它們的路徑。在另一台電腦上開啟專案時，Vitascene 會在此處列出的資料夾中尋找缺失的檔案。用 **New** 新增資料夾，用 **Remove** 刪除資料夾。

> :exclamation: 不會搜尋子資料夾。


## <a name="E.4"></a> *E.4* 撤銷與重做

<kbd>Ctrl</kbd>+<kbd>Z</kbd> 撤銷上一步；**Edit** 選單中的 **Redo** 可恢復。


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* 在影片剪輯軟體中使用 Vitascene

在所有影片剪輯軟體中，Vitascene 的使用方式都相同：

1. 將 Vitascene **濾鏡** 應用到片段上，或將 Vitascene **轉場** 放到兩個片段之間。
2. 從特效設定中開啟 Vitascene。
3. 選擇並調整預設。
4. 按 <kbd>F12</kbd> 返回。設定會儲存在片段中。

以下各節說明各項目的位置。

+ [*F.1* Adobe Premiere Pro](#F.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X 和 Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* 顯示卡](#F.8)

> :bulb: 支援的軟體版本請參見 [按影片剪輯軟體分類的外掛](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html) 一覽。

操作步驟處處相同，只有視窗和選單的名稱不同，這些名稱列在各軟體的表格中。

**作為濾鏡**

![](./m/f-filter.png "作為濾鏡的 Vitascene")

1. 在軟體的特效視窗中開啟分組（表格中的 **位置**）。
2. 將 **Vitascene** 拖曳到片段上（**新增**）。
3. 在特效設定中開啟 Vitascene 視窗（**開啟**）。

**作為轉場**

![](./m/f-transition.png "作為轉場的 Vitascene")

1. 在特效視窗中開啟轉場分組。
2. 將 **Vitascene** 拖曳到兩個片段之間。
3. 在轉場設定中開啟 Vitascene 視窗。

> :exclamation: 在 DaVinci Resolve 中，第 2 步請選擇 **Open FX** › **proDAD** 下的特效 **Vitascene v6**（參見 [*F.4*](#F.4)）。在 Wondershare Filmora 中沒有第 3 步，每個預設都是一個單獨的特效（參見 [*F.6*](#F.6)）。

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


## <a name="F.1"></a> *F.1* Adobe Premiere Pro

產品資訊：[proDAD for Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

| | 濾鏡 | 轉場 |
|---|---|---|
| 位置 | **Effects** › **Video Effects** › **proDAD** | **Effects** › **Video Transitions** › **proDAD** |
| 新增 | 拖曳到片段上 | 拖曳到兩個片段之間 |
| 開啟 | **Effect Controls** › Vitascene › **Setup** | 按一下轉場 › **Effect Controls** › **Custom** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

產品資訊：[proDAD for EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | 濾鏡 | 轉場 |
|---|---|---|
| 位置 | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| 新增 | 拖曳到片段上 | 拖曳到兩個片段之間 |
| 開啟 | 按兩下 **Information palette** 中的條目 | 按兩下 **Information palette** 中的條目 |


在 Vitascene 中的每次修改都會立即顯示在 EDIUS 的預覽中。


## <a name="F.3"></a> *F.3* MAGIX Video Pro X 和 Video deluxe

產品資訊：[proDAD for MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | 濾鏡 | 轉場 |
|---|---|---|
| 位置 | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| 新增 | 選中片段，然後按一下 **Vitascene** | 拖曳到兩個重疊片段的過渡處 |
| 開啟 | 直接啟動 | 在轉場上按右鍵 › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

產品資訊：[proDAD for DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

在 Resolve 中使用特效 **Vitascene v6**。按一下 **Edit...** 開啟 Vitascene 視窗，在其中選擇並調整預設。

| | 濾鏡 | 轉場 |
|---|---|---|
| 位置 | **Edit** 頁面 › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | **Edit** 頁面 › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| 新增 | 拖曳到片段上 | 拖曳到兩個片段之間的剪下點（先縮短片段，留出轉場素材） |
| 開啟 | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | 按一下轉場 › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

在選擇預設之前，Resolve 會顯示棋盤格圖案。按 <kbd>F12</kbd>，或關閉 Vitascene 視窗並在詢問時選擇 **Yes**，即可返回 Resolve。

> :bulb: **Vitascene Instant-FX:** 通過另一個安裝程式，可以將 Vitascene 另外安裝為現成特效合集。此時每個預設都顯示為單獨的條目，分佈在 51 個分組中，例如 **Vitascene Film Look FX / Film Look**，並帶有後綴「-- Vitascene」。這些特效按原樣應用，沒有 **Edit...** 按鈕。
>
> 如果兩者都已安裝，可調整的 Vitascene 始終位於 **Open FX** › **proDAD** › **Vitascene v6**。以「Vitascene」開頭的分組屬於 Instant-FX。產品資訊：[Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

產品資訊：[proDAD for VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | 濾鏡 | 轉場 |
|---|---|---|
| 位置 | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| 新增 | 拖曳到片段上 | 拖曳到兩個重疊片段之間 |
| 選擇預設 | 在 **Video Event FX** 視窗的預設清單中 | 在轉場視窗的預設清單中 |


每個分組對應一個條目，例如 **Vitascene Film Look**。分組中的各個預設在 VEGAS 中作為預設選擇。


## <a name="F.6"></a> *F.6* Wondershare Filmora

每個預設都顯示為單獨的特效，按特效包和分組排列。這裡的預設同樣按原樣應用，不會開啟 Vitascene 視窗。

| | 濾鏡 | 轉場 |
|---|---|---|
| 位置 | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| 新增 | 拖曳到片段上 | 拖曳到兩個片段之間 |


> :exclamation: 要在顯示卡上快速計算，必須在 Filmora 中開啟 **Use GPU**。


## <a name="F.7"></a> *F.7* Pinnacle Studio

產品資訊：[proDAD for Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | 濾鏡 | 轉場 |
|---|---|---|
| 位置 | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| 新增 | 拖曳到片段上 | 拖曳到片段末尾 |
| 開啟 | 按兩下片段中的洋紅色線條 › **Edit** | 在轉場上按右鍵 › **Transition effects** › **Edit** › **Edit** |


從 Vitascene 返回後，在 Studio 的對話方塊中按一下 **OK** 確認。


## <a name="F.8"></a> *F.8* 顯示卡

Vitascene 始終在顯示卡上計算。畫面是否還直接在顯示卡上與軟體交換，取決於軟體及其設定：

| 影片剪輯軟體 | 快速路徑 |
|---|---|
| Adobe Premiere Pro | 渲染器 **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | GPU 處理 **CUDA** 或 **OpenCL** |
| MAGIX | 自動 |
| Wondershare Filmora | 開啟 **Use GPU** |
| VEGAS Pro、EDIUS、Pinnacle Studio | 通過記憶體交換 |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* 說明、資訊、更新

**Help** 選單中包含：

| 命令 | 作用 |
|---|---|
| **Manual ...** | 開啟本手冊（<kbd>F1</kbd>） |
| **About Vitascene ...** | 顯示版本和許可證 |
| **Activate...** / **Import licence file ...** | 解鎖 Vitascene |
| **Service update ...** | 檢查新版本 |
| **In case of problems, please send us an E-mail...** | 準備技術支援請求 |
| **Open Vitascene homepage...** | 技巧、常見問題和新聞 |

網上資源：

- 常見問題：[https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- 手冊與教程：[https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- 聯絡技術支援：[https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* 快捷鍵

| 按鍵 | 作用 | 參見 |
|:---|:---|:---|
| <kbd>F12</kbd> | 儲存並返回影片剪輯軟體 | [*F*](#F) |
| <kbd>F1</kbd> | 開啟手冊 | [*G*](#G) |
| <kbd>空白鍵</kbd> | 開始和停止播放 | [*D.1*](#D.1) |
| <kbd>Del</kbd> | 刪除時間游標處的關鍵影格 | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | 放大 / 縮小預覽 | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | 撤銷 | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | 儲存專案 | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | 開啟專案 | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | 退出 | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* 特效包

Vitascene 6 包含 20 個特效包，共 1,972 個預設：294 個濾鏡和 1,678 個轉場。

### 濾鏡

| 特效包 | 預設數 | 內容 |
|---|---:|---|
| Film Look FX | 63 | 電影風格、極端風格和老電影 |
| Art Look FX | 43 | 著色電影風格、藝術與對比風格 |
| Defocus/Blur FX | 15 | 模糊與散景 |
| Photo Frame FX | 36 | 相框、遮罩和畫中畫 |
| Lights/Reflections FX | 44 | 光線、閃光、星光、聚光燈 |
| Text/Logo FX | 74 | 用於文字和標誌的光線、光效、陰影、光環和斜面 |
| View FX | 19 | 玻璃、汙漬和移軸 |

### 轉場

| 特效包 | 預設數 | 內容 |
|---|---:|---|
| Text | 48 | 帶文字效果的轉場 |
| Only IN/OUT | 172 | 僅用於淡入或淡出的特效 |
| Defocus and Blur | 25 | 帶模糊和散景的柔和轉場 |
| Glitch | 316 | 數字故障 |
| Seamless | 671 | 帶運動的無縫轉場 |
| Spectral | 153 | 色譜和光的折射 |
| Ripples | 43 | 波紋和圓環 |
| Lights and Reflections | 68 | 閃粉、閃光、光效和光線 |
| Glow | 37 | 發光擦除 |
| Fire and Ice | 33 | 燃燒、冰霜、彩虹 |
| Misc | 31 | 形狀、徑向及其他 |
| Classics | 24 | 經典轉場 |
| Stripe | 57 | 條紋、磚塊、回聲、扇形、翻頁、軌跡 |


<div style="page-break-after: always;"></div>

## *X.3* <a name="prodad"></a> 關於 proDAD

proDAD 自 1990 年起開發影片特效和影片剪輯軟體，產品包括 Mercalli（防抖）、Heroglyph（字幕）和 Vitascene（光效與畫面特效）。這些產品既可獨立執行，也可作為外掛在眾多影片剪輯軟體中使用。

![proDAD Logo](./m/prodad.png "proDAD Logo")

### <a name="contact"></a> 聯絡方式

- 電子郵件：[support@prodad.com](mailto:support@prodad.com)
- 電話：+49 (0)7462 9459 0
- 地址：proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Germany
- 網站：[www.proDAD.com](https://www.prodad.com)
- 聯絡表單：[https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> 版權

Copyright proDAD GmbH. 保留所有權利。

安裝即表示您接受安裝程式顯示的許可協議。文中提及的所有產品和品牌均為其各自所有者的商標。本手冊經過精心編寫，但無法完全排除錯誤。保留技術和外觀變更的權利。

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Germany * HRB 1077
