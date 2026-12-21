<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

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

Vitascene 是一套光效與影片特效軟體。它可以作為獨立程式執行，也可以作為外掛程式在許多影片剪輯軟體中使用，例如 Adobe Premiere Pro、DaVinci Resolve、EDIUS、MAGIX 和 VEGAS Pro。Vitascene 可以作為 **濾鏡** 應用到片段上，也可以作為 **轉場** 放在兩個片段之間。

軟體提供近 2,000 個現成的預設：電影風格、模糊與散景、光線與高光、帶 Alpha 色版的文字與圖形特效，以及數百種轉場，從劃像、縮放和扭曲到 300 多種故障 (Glitch) 特效。亮度、對比和色彩都可以調整，並可用關鍵影格隨時間控制。Vitascene 在顯示卡上運算，即使在最高 8K 的高解析度下也能即時顯示預覽。

使用方法很簡單：選擇預設，按需調整，完成。

產品頁面：[https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Vitascene 6 產品頁面上線後更換連結。介紹依據 V5 PRO 頁面 (2026-12-18)。 -->

---

**軟體開發者：** Holger Burkarth<br>
**手冊作者：** Holger Burkarth。本文件在 AI 的協助下編寫。<br>
**Holger Burkarth 的網路資訊：** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: 加入 Holger 的 LinkedIn 連結。 -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> 目錄

+ [*p.2* 關於 proDAD](#prodad)
+ [*p.3* 聯絡方式與法律資訊](#contact)
+ [*p.4* Vitascene 6 新功能](#new-features)
+ [*p.5* 系統要求](#system-requirements)
+ [*p.6* 安裝](#installation)
+ [*p.7* 啟用與授權](#activation)
+ [*p.8* 主介面](#MainUI)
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


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> 關於 proDAD

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD 是一家德國公司，專門開發和銷售高品質的影片與影像編輯軟體。自 1990 年成立以來，proDAD 已成為影片編輯創新解決方案的知名供應商。

proDAD 將數位影像與影片技術的經驗與自有的軟體開發結合。產品提供最佳化、編輯和設計影片與影像的工具：特效、濾鏡、防震等。它們操作簡單、效能出色、品質優異，適合初學者，也適合專業人士。

重點之一是影片防震。proDAD 開發了多項專利技術，能有效減少晃動，帶來穩定、專業的畫面。許多電影、電視和運動領域的專業人士都在使用這項技術。

proDAD 與主要的影片剪輯軟體廠商密切合作。產品可作為獨立程式使用，也能以外掛程式的形式無縫整合到現有的影片剪輯軟體中。全球的影片剪輯師、電影製作人、YouTuber 及其他創作者都用它們製作令人印象深刻的影片。


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> 聯絡方式與法律資訊

### 聯絡資訊

proDAD 樂意回答您關於本程式的所有問題。

- **電子郵件：** [support@prodad.com](mailto:support@prodad.com)
- **電話：** +49 (0)7462 9459 0
- **郵寄地址：** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Germany
- **網站：** [www.proDAD.com](https://www.prodad.com)
- **聯絡表單：** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> 授權與版權資訊

**Vitascene** 是由 proDAD GmbH 開發和銷售的專有軟體產品。Copyright © 2027 proDAD GmbH. 版權所有。軟體的使用受 proDAD GmbH 授權條款約束。文中提及的所有產品和品牌均為其各自所有者的商標。

### 授權協議

- **安裝：** 安裝本軟體即表示您同意版權條款、授權協議和授權程序。
- **使用：** proDAD GmbH 授予您在一台電腦上按預期用途使用本產品的權利。
- **責任：** 任何索賠的責任範圍僅限於更換產品或產品的購買價格。proDAD GmbH 及其授權方對因無法使用本產品而造成的損失不承擔責任。
- **文件：** 本手冊經過精心編寫；但 proDAD 對不正確的說明或資訊所造成的後果不承擔責任。保留技術和外觀變更的權利。

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Germany * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Vitascene 6 新功能

與 Vitascene 5 相比，變化主要在內部：

- **藉助顯示卡更快:** Vitascene 現在使用 Direct3D 11 進行計算。只要影片剪輯軟體支援，畫面就直接在顯示卡上交換（例如 Adobe Premiere Pro 中的 CUDA，DaVinci Resolve 中的 OpenCL 或 CUDA）。預覽和匯出因此明顯加快。
- **更高的色彩深度:** 在 Premiere Pro、DaVinci Resolve 和 VEGAS Pro 中，Vitascene 也能以 32 位浮點處理畫面。
- **新增影片剪輯軟體:** Vitascene 現在也支援 Wondershare Filmora 以及常用軟體的最新版本（參見 [*F* 在影片剪輯軟體中使用 Vitascene](#F)）。
- **直接在 Premiere Pro 中使用預設：** 全部 1,972 個預設都在 Premiere Pro 的 Effects 面板中的 **Presets** › **Vitascene** 下，每個都附有預覽圖 (參見 [*F.1.1*](#F.1.1))。
- **全新介面:** 深色、更簡潔的設計，新圖示，以及預設搜尋。

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.5* <a name="system-requirements"></a> 系統要求

- Windows 10 或 11，64 位
- 支援 Direct3D 11 的顯示卡
- 一款受支援的影片剪輯軟體（參見 [*F*](#F)）

最新資訊請見產品頁面：[Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

## *p.6* <a name="installation"></a> 安裝

安裝程式會安裝 Vitascene，並為找到的所有影片剪輯軟體設定外掛程式。之後請重新啟動影片剪輯軟體，讓它找到 Vitascene 特效。

- 試用版：[https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- 從舊版本升級：[https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> 啟用與授權

### <a name="activation-steps"></a> 啟用 Vitascene

購買後，您會收到一組啟用碼 (序號)，電子交付時以電子郵件寄送。啟用 Vitascene 的步驟：

> 1. 啟動 Vitascene，可以作為獨立程式，也可以從影片剪輯軟體作為外掛程式啟動。

> 2. 在 **說明** 選單中選擇 **啟用...**。

![含有「啟用」命令的「說明」選單](./m/activate-menu.png)

> 3. 輸入啟用碼，然後按一下 **啟用**。

> :exclamation: 啟用時電腦需要連上網際網路。如果失敗，請檢查啟用碼和安全性設定 (例如防火牆)，然後再試一次。

一組啟用碼適用於獨立程式和所有外掛程式，並在一台電腦上有效。若要將 Vitascene 移到另一台電腦，請在您的客戶帳戶中重設啟用 (見下文)，然後在新電腦上用同一組啟用碼啟用 Vitascene。

### <a name="account"></a> prodad.com 客戶帳戶

請在 [www.prodad.com](https://www.prodad.com) 使用購買時的電子郵件地址建立客戶帳戶，並透過確認郵件中的連結確認帳戶。之後您可以在右上角的 **我的帳戶** › **購買紀錄** 中找到：

- 所有已購買的產品及其啟用碼，
- 每組啟用碼旁的 **重設啟用** 按鈕。這樣啟用碼就會再次可用，例如用於新電腦或重新安裝的電腦。

- 建立並確認帳戶：[https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- 自行重設啟用：[https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- 遺失啟用碼：[https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

如果您從技術支援收到授權檔，請透過 **說明** › **匯入授權檔 ...** 載入。

<!-- TODO: 檢查 6.0 的啟用對話方塊。 -->

### <a name="demo-mode"></a> 如何辨識試用版

未啟用時，Vitascene 以試用版執行。可以試用所有特效，但影片剪輯軟體中的結果帶有浮水印。您可以透過以下幾點辨識試用版：

- **標題列：** 程式名稱後面顯示 **[ 未註冊 ]**。
- **資訊視窗：** 在 **說明** › **關於 Vitascene...** 中，授權人姓名的位置顯示 **尚未註冊程式 !**。
- 預覽和匯出的影片中有 **浮水印**。

啟用後，這些提示會消失。

### <a name="licenses"></a> 授權：Full 與 LE

| | Full | LE |
|---|---|---|
| 預設 | 全部 1,972 個 (294 個濾鏡，1,678 個轉場) | 部分 (Vitascene 5：超過 320 個) |
| 獨立程式與外掛程式 | 是 | 是 |
| DaVinci Resolve：具有獨立視窗的 Vitascene，預設可調整 | 是 | 否 |

價格和確切內容請見 [產品頁面](https://www.prodad.com/VitaScene-V5-PRO-103685.html)。您購買的授權和啟用碼可在 [客戶帳戶](#account) 中查看。

### <a name="vitascene-ofx"></a> Vitascene 與 Vitascene OFX

除了 Vitascene (Full 和 LE)，還有一個適用於 DaVinci Resolve 和 VEGAS Pro 的獨立產品 **Vitascene OFX**。它需要另外購買和安裝。

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| 內容 | 一個開啟 Vitascene 視窗的特效，在視窗中選擇並調整預設 | 每個預設都是影片剪輯軟體中獨立的現成特效 (Resolve 中有 51 個群組) |
| 調整 | 預設可自由調整，支援關鍵影格 | 只有影片剪輯軟體的設定，沒有 Vitascene 視窗 |
| 獨立程式 | 是 | 否 |
| 影片剪輯軟體 | [*F*](#F) 章中的全部 | DaVinci Resolve、VEGAS Pro |
| 產品頁面 | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

本手冊介紹的是 Vitascene。Vitascene OFX 的現成特效 (也稱為「Instant-FX」) 不在本手冊範圍內。


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> 主介面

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

> :bulb: 在 Premiere Pro 中更快：直接從 **Presets** › **Vitascene** 將預設拖曳到片段上 (參見 [*F.1.1*](#F.1.1))。

> 1. 將特效 **Vitascene** 從影片特效（**proDAD** 資料夾）拖曳到時間軸上的片段上。

> 2. 用片段特效設定中的按鈕開啟 Vitascene。

> 3. 在預設清單頂部選擇一個分組，例如 **Film Look**。按一下縮圖，特效立即顯示在 [*C* 預覽](#C) 中。

![](./m/workshop-quickstart-2.png "選擇預設")

> :bulb: 預設上方的搜尋欄位可以按名稱尋找特效，例如「Heart」。

> 4. 按需調整特效，例如亮度或強度（參見 [*B* 調整特效](#B)）。

> 5. 按 <kbd>F12</kbd> 或按一下 **回到編輯程式** 按鈕返回。Vitascene 會自動將設定儲存到片段中。

![](./m/workshop-quickstart-3.png "返回影片剪輯軟體")

以後要修改特效時，從片段的特效設定中再次開啟 Vitascene 即可。


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* 用關鍵影格為濾鏡製作動畫

特效不必在整個時長內保持不變。使用關鍵影格，可以讓它例如慢慢出現。示例：文字後方逐漸增強的光線（**Rays**）。

> 1. 將 Vitascene 應用到片段，並從分組 **Text/Logo + Rays** 中選擇一個預設（參見 [*W.1*](#workshop-quick-start)）。

> 2. 在時間軸下方開啟 **主畫格**。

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

- **導覽列:** 按通常工作順序排列的頁面。
- **樹狀檢視:** 以樹形顯示目前特效的所有組成部分。

在導覽底部進行切換。

+ [*A.1* 區域](#A.1)
+ [*A.2* 後退與前進](#A.2)


## <a name="A.1"></a> *A.1* 區域

| 區域 | 用途 |
|---|---|
| **濾鏡 - 預設項目** | 選擇預設（在轉場中為轉場預設） |
| **視訊 A** / **視訊 B** | 特效的來源；在影片剪輯軟體中為片段的影片 |
| **濾鏡** | 特效本身的滑桿，參見 [*B*](#B) |
| **顏色調整** | 亮度、對比度、飽和度、色調、伽瑪 |
| **預覽** | 生成計算好的預覽，參見 [*C.3*](#C.3) |
| **匯出** | 輸出動畫或單幀影像，參見 [*E.2*](#E.2) |
| **設定** | 參見 [*E.3*](#E.3) |
| **最近開啟的專案** | 開啟以前的專案 |


## <a name="A.2"></a> *A.2* 後退與前進

與網頁瀏覽器一樣，用 **上一步** 和 **下一步** 在最近訪問的頁面之間跳轉。兩個命令都在 **其他功能** 選單中。


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* 調整特效

![](./m/ui-b.png "預設與滑桿")

上方是預設，下方是所選特效的滑桿。每個預設都是一個完整的特效，滑桿用於修改它。

+ [*B.1* 選擇預設](#B.1)
+ [*B.2* 使用滑桿](#B.2)
+ [*B.3* 來源：視訊 A 和 視訊 B](#B.3)
+ [*B.4* 色彩校正](#B.4)
+ [*B.5* 暫停特效](#B.5)


## <a name="B.1"></a> *B.1* 選擇預設

- 用上方的清單選擇分組，例如 **Film Look** 或 **Sparkle**。旁邊的箭頭可返回上一級分組。
- 按一下縮圖即可應用預設。所選預設帶有彩色邊框。
- 搜尋欄位可按名稱尋找預設。
- 右上角的按鈕用於選擇清單的顯示方式（大圖示、小圖示、清單）。

> :bulb: 預設下方有 **特殊化** 滑桿。它彙集了所選預設最重要的調節項，無需切換頁面。


## <a name="B.2"></a> *B.2* 使用滑桿

![](./m/slider.png "帶有最小值、初始值和最大值按鈕的滑桿")

除滑桿外，每個調節項還有三個按鈕和一個數值欄位：

- **拖曳滑桿:** 粗略修改數值。
- **左右按鈕:** 跳到常用的最小值或最大值。
- **中間按鈕（例如「0 %」或「中性」）:** 恢復為初始值。
- **數值欄位:** 精確輸入數值；旁邊的小箭頭可逐步修改。

開啟 **主畫格** 時，每次修改都會在目前時間點建立一個關鍵影格（參見 [*D.3*](#D.3)）。


## <a name="B.3"></a> *B.3* 來源：視訊 A 和 視訊 B

在影片剪輯軟體中，**視訊 A** 是應用了濾鏡的片段。在轉場中，**視訊 A** 是第一個片段，**視訊 B** 是第二個片段。通常無需在此設定。

在 **填滿類型** 中，可以用單色（**單色**）或 **影像 / 動畫** 代替影片，例如為標誌新增特效。


## <a name="B.4"></a> *B.4* 色彩校正

用 **亮度**、**對比度**、**飽和度**、**色相** 和 **Gamma 值** 使結果與影片相匹配。中間的 **中性** 按鈕可重置各項數值。


## <a name="B.5"></a> *B.5* 暫停特效

按住預覽上方的 **暫停特效** 按鈕，即可檢視沒有特效的影片。這樣可以快速對比前後效果。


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

在 **檢視** 選單中可選擇 **慢 - 快**、**中**、**佳** 和 **高品質 - 最終結果**。較低的質量可使預覽更流暢，但不影響影片剪輯軟體中的最終結果。


## <a name="C.3"></a> *C.3* 計算好的預覽

如果特效太複雜而無法流暢播放，可在導覽的 **預覽** 中計算預覽動畫。之後它會以全速播放。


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

- **開啟:** 時間軸下方的 **主畫格** 核取方塊。
- **設定:** 將時間游標放到所需時間點，然後修改調節項。關鍵影格以菱形顯示在時間軸上。
- **修改:** 將時間游標放到關鍵影格上，然後調整調節項。
- **刪除:** 將時間游標放到關鍵影格上，然後按 <kbd>Del</kbd>。

兩個關鍵影格之間的數值由 Vitascene 自動計算，因此特效會平滑變化。關閉 **主畫格** 時，每次修改都作用於整個時長。

實作教學 [*W.2*](#workshop-keyframes) 逐步演示了一個示例。


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* 專案與設定

![](./m/ui-e.png "選單列和工具列")

+ [*E.1* 專案](#E.1)
+ [*E.2* 匯出](#E.2)
+ [*E.3* 設定](#E.3)
+ [*E.4* 撤銷與重做](#E.4)


## <a name="E.1"></a> *E.1* 專案

在影片剪輯軟體中，Vitascene 將設定儲存在片段中。只有在想儲存或傳遞特效時，才需要單獨的專案。命令位於 **檔案** 選單和工具列中：

| 命令 | 作用 |
|---|---|
| **開新專案** | 從空白特效開始 |
| **開啟 ...** | 載入已儲存的 Vitascene 專案 |
| **儲存** / **另存新檔 ...** | 儲存專案 |
| **附加專案 ...** | 在末尾追加另一個專案 |
| **回到編輯程式** | 儲存並返回影片剪輯軟體（<kbd>F12</kbd>） |


## <a name="E.2"></a> *E.2* 匯出

在 **匯出** 中，可以將特效輸出為 **動畫**（影片檔案）或 **單畫格**（影像序列）。當需要在影片剪輯軟體之外使用特效時（例如作為背景）很有用。作為外掛正常使用時由影片剪輯軟體渲染，無需匯出。


## <a name="E.3"></a> *E.3* 設定

### <a name="E.3.1"></a> *E.3.1* 影像和動畫的搜尋路徑

專案中不包含所用的影像和動畫本身，只儲存它們的路徑。在另一台電腦上開啟專案時，Vitascene 會在此處列出的資料夾中尋找缺失的檔案。用 **新增** 新增資料夾，用 **移除** 刪除資料夾。

> :exclamation: 不會搜尋子資料夾。


## <a name="E.4"></a> *E.4* 撤銷與重做

<kbd>Ctrl</kbd>+<kbd>Z</kbd> 撤銷上一步；**編輯** 選單中的 **取消復原** 可恢復。


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* 在影片剪輯軟體中使用 Vitascene

在所有影片剪輯軟體中，Vitascene 的使用方式都相同：

1. 將 Vitascene **濾鏡** 應用到片段上，或將 Vitascene **轉場** 放到兩個片段之間。
2. 從特效設定中開啟 Vitascene。
3. 選擇並調整預設。
4. 按 <kbd>F12</kbd> 返回。設定會儲存在片段中。

以下各節說明各項目的位置。

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Effects 面板中的預設](#F.1.1)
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


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

產品資訊：[proDAD for Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Effects 面板中的預設

在 Premiere Pro 中，您可以直接在 **Effects** 面板的 **Presets** › **Vitascene** 下找到所有 Vitascene 預設，每個都附有預覽圖。您可以馬上看到預設的效果，只要拖曳一次就能套用到片段上，不需要開啟 Vitascene 視窗。

**濾鏡預設**

![](./m/f-premiere-presets-filter.png "Premiere Pro 中的濾鏡預設")

1. 在 **Effects** 面板中開啟 **Presets** › **Vitascene** 資料夾。
2. 在 **Filters** 下開啟一個群組，例如 **Film Look**。
3. 將預設拖曳到片段上。

<div style="page-break-after: always;"></div>

**轉場預設**

![](./m/f-premiere-presets-transition.png "Premiere Pro 中的轉場預設")

1. 在 **Effects** 面板中開啟 **Presets** › **Vitascene** 資料夾。
2. 在 **Transitions** 下開啟一個群組，例如 **Glow Wipes**。
3. 將預設拖曳到兩個片段之間的剪接點上。

這些資料夾對應 Vitascene 視窗中的群組。濾鏡預設會加入特效 **Vitascene**，轉場預設會加入轉場 **Vitascene Transition**。對於轉場，您也可以直接在 **Effect Controls** 中切換群組和預設。之後開啟 Vitascene 視窗時 (參見 [*F.1.2*](#F.1.2))，所選的預設已經標示出來，您可以接著調整。

> :bulb: 使用 **Effects** 面板上方的搜尋欄位，也可以依名稱找到預設，例如「Glow Wipe」。

### <a name="F.1.2"></a> *F.1.2* 插入並開啟 Vitascene 特效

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

在 Resolve 中，Vitascene 的特效名稱是 **Vitascene v6**。它是一個容器：按 **Edit...** 按鈕開啟 Vitascene 視窗，在其中選擇並調整預設。

| | 濾鏡 | 轉場 |
|---|---|---|
| 位置 | **Edit** 頁面 › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | **Edit** 頁面 › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| 新增 | 拖曳到片段上 | 拖曳到兩個片段之間的剪下點（先縮短片段，留出轉場素材） |
| 開啟 | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | 按一下轉場 › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

在選擇預設之前，Resolve 會顯示棋盤格圖案。按 <kbd>F12</kbd>，或關閉 Vitascene 視窗並在詢問時選擇 **Yes**，即可返回 Resolve。

> :bulb: **Vitascene OFX 是獨立產品。** 如果您也安裝了它，會在 **Open FX** 中看到另外 51 個名稱以「Vitascene」開頭的群組，例如 **Vitascene Film Look FX / Film Look**。其中每個預設都是帶有「-- Vitascene」字尾的現成特效，沒有 Vitascene 視窗，也沒有 **Edit...**。這些特效不屬於 Vitascene Full 或 LE (參見 [Vitascene 與 Vitascene OFX](#vitascene-ofx))。
>
> 可調整的 Vitascene 一律位於 **Open FX** › **proDAD** › **Vitascene v6**。產品頁面：[Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)、[Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html)、[proDAD for DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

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

**說明** 選單中包含：

| 命令 | 作用 |
|---|---|
| **使用手冊 ...** | 開啟本手冊（<kbd>F1</kbd>） |
| **關於 Vitascene...** | 顯示版本和許可證 |
| **啟用...** / **匯入授權檔 ...** | 解鎖 Vitascene |
| **服務更新 ...** | 檢查新版本 |
| **如有問題，請傳送電子郵件給我們 ...** | 準備技術支援請求 |
| **開啟 Vitascene 首頁 ...** | 技巧、常見問題和新聞 |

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
