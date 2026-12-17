<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-17 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (zh-cn). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/zh-cn.json).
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

![](./m/splash.png "proDAD Vitascene 6 启动画面")

Vitascene 是一套用于视频编辑软件的光效与画面特效。Vitascene 可以作为 **滤镜** 应用到片段上，也可以作为 **转场** 放在两个片段之间。软件提供近 2,000 个现成的预设：从电影风格、模糊和光线，到文字与标志特效，以及数百种转场。

使用方法很简单：选择预设，按需调整，完成。想要更进一步时，可以用几个滑块修改特效，或者用关键帧让特效随时间变化。

> 本文档由 Holger Burkarth 在 AI 的协助下编写。

> :bulb: 在此版本中，Vitascene 和视频编辑软件界面中的名称以英文给出。


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> 目录

+ [*p.2* Vitascene 6 新功能](#new-features)
+ [*p.3* 系统要求](#system-requirements)
+ [*p.4* 安装与激活](#activation)
+ [*p.5* 主界面](#MainUI)
+ [*W* 实例教程](#workshops)
+ [*A* 导航](#A)
+ [*B* 调整特效](#B)
+ [*C* 预览](#C)
+ [*D* 时间线与关键帧](#D)
+ [*E* 项目与设置](#E)
+ [*F* 在视频编辑软件中使用 Vitascene](#F)
+ [*G* 帮助、信息、更新](#G)
+ [*X.1* 快捷键](#short-cuts)
+ [*X.2* 特效包](#effect-packs)
+ [*X.3* 关于 proDAD、联系方式、版权](#prodad)


<div style="page-break-after: always;"></div>

## *p.2* <a name="new-features"></a> Vitascene 6 新功能

与 Vitascene 5 相比，变化主要在内部：

- **借助显卡更快:** Vitascene 现在使用 Direct3D 11 进行计算。只要视频编辑软件支持，画面就直接在显卡上交换（例如 Adobe Premiere Pro 中的 CUDA，DaVinci Resolve 中的 OpenCL 或 CUDA）。预览和导出因此明显加快。
- **更高的色彩深度:** 在 Premiere Pro、DaVinci Resolve 和 VEGAS Pro 中，Vitascene 也能以 32 位浮点处理画面。
- **新增视频编辑软件:** Vitascene 现在也支持 Wondershare Filmora 以及常用软件的最新版本（参见 [*F* 在视频编辑软件中使用 Vitascene](#F)）。
- **全新界面:** 深色、更简洁的设计，新图标，以及预设搜索。

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.3* <a name="system-requirements"></a> 系统要求

- Windows 10 或 11，64 位
- 支持 Direct3D 11 的显卡
- 一款受支持的视频编辑软件（参见 [*F*](#F)）

最新信息请见产品页面：[Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Link auf die Produktseite von Vitascene 6 umstellen. -->


## *p.4* <a name="activation"></a> 安装与激活

安装程序会安装 Vitascene，并为找到的所有视频编辑软件设置插件。之后请重新启动视频编辑软件，以便它找到 Vitascene 特效。

- 试用版：[https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- 从旧版本升级：[https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)

没有许可证时，Vitascene 以试用模式运行：可以试用所有特效，但结果带有水印。要解锁，请在 **Help** 菜单中选择 **Activate...** 或 **Import licence file ...**（参见 [*G*](#G)）。


<div style="page-break-after: always;"></div>

# *p.5* <a name="MainUI"></a> 主界面

Vitascene 从视频编辑软件中以独立窗口打开。独立版具有相同的界面。

![主窗口](./m/mainui.png "Vitascene 6 主窗口，标有区域 A 到 G")

+ [*A* 导航](#A)：选择 Vitascene 的区域和页面
+ [*B* 调整特效](#B)：选择预设并设置滑块
+ [*C* 预览](#C)：查看结果
+ [*D* 时间线与关键帧](#D)：播放、选择时间点、随时间变化
+ [*E* 项目与设置](#E)：菜单栏和工具栏
+ [*F* 在视频编辑软件中使用 Vitascene](#F)：添加特效并返回
+ [*G* 帮助、信息、更新](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* 实例教程

+ [*W.1* 快速入门](#workshop-quick-start)
+ [*W.2* 用关键帧为滤镜制作动画](#workshop-keyframes)
+ [*W.3* 调整转场](#workshop-transition)
+ [*W.4* 保存自己的预设](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* 快速入门

下面介绍如何将 Vitascene 滤镜应用到片段上。以 Adobe Premiere Pro 为例；在其他软件中，相关项目位于第 [*F*](#F) 章所述的位置。

> :exclamation: 实例教程使用 Vitascene 窗口。在 DaVinci Resolve 中请使用特效 **Vitascene v6**（参见 [*F.4*](#F.4)）。在 Wondershare Filmora 中，预设直接在软件中选择，不再进一步调整（参见 [*F.6*](#F.6)）。

> 1. 将特效 **Vitascene** 从视频特效（**proDAD** 文件夹）拖到时间线上的片段上。

> 2. 用片段特效设置中的按钮打开 Vitascene。

> 3. 在预设列表顶部选择一个分组，例如 **Film Look**。单击缩略图，特效立即显示在 [*C* 预览](#C) 中。

![](./m/workshop-quickstart-2.png "选择预设")

> :bulb: 预设上方的搜索框可以按名称查找特效，例如“Heart”。

> 4. 按需调整特效，例如亮度或强度（参见 [*B* 调整特效](#B)）。

> 5. 按 <kbd>F12</kbd> 或单击 **back to the editing program** 按钮返回。Vitascene 会自动将设置保存到片段中。

![](./m/workshop-quickstart-3.png "返回视频编辑软件")

以后要修改特效时，从片段的特效设置中再次打开 Vitascene 即可。


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* 用关键帧为滤镜制作动画

特效不必在整个时长内保持不变。使用关键帧，可以让它例如慢慢出现。示例：文字后方逐渐增强的光线（**Rays**）。

> 1. 将 Vitascene 应用到片段，并从分组 **Text/Logo + Rays** 中选择一个预设（参见 [*W.1*](#workshop-quick-start)）。

> 2. 在时间线下方打开 **Keyframes**。

![](./m/workshop-keyframes-1.png "打开关键帧")

> 3. 将时间光标放在开头。把光线强度滑块拖到较低的值。Vitascene 会在该处自动创建一个关键帧。

> 4. 将时间光标放在大约中间位置，把同一个滑块拖到较高的值。这样就创建了第二个关键帧。

![](./m/workshop-keyframes-2.png "时间线上的两个关键帧")

> 5. 播放特效（<kbd>空格</kbd> 或播放按钮）。光线在两个关键帧之间逐渐增强。

> 6. 按 <kbd>F12</kbd> 返回视频编辑软件。

> :bulb: 要删除关键帧，将时间光标放在关键帧上并按 <kbd>Del</kbd>。详见 [*D.3*](#D.3)。


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* 调整转场

> 1. 从软件的转场中将 **Vitascene** 拖到两个片段之间（参见 [*F*](#F)）。

> 2. 从转场设置中打开 Vitascene。

> 3. 在 **Transition Group** 中选择一个分组，例如 **Shape Wipes**，然后单击一个预设。

![](./m/workshop-transition-1.png "选择转场预设")

> 4. 在预览中播放转场。在时间线上可以看到片段 A 如何过渡到片段 B。

> 5. 用滑块修改例如光的颜色或边缘的柔和度（参见 [*B*](#B)）。

> 6. 按 <kbd>F12</kbd> 返回视频编辑软件。

> :exclamation: 转场的长度由视频编辑软件决定。请在视频编辑软件中修改，而不是在 Vitascene 中。


## <a name="workshop-own-preset"></a> *W.4* 保存自己的预设

当特效调整到满意时，可以将其保存为自己的预设，在其他片段中再次使用。

> 1. 完整设置特效。

> 2. 在预设列表中将其保存为新预设并命名。

> 3. 在其他片段中，可在同一列表中找到该预设，单击一次即可应用。


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* 导航

![](./m/ui-a.png "导航")

在窗口左侧选择要处理的内容。导航可以以两种方式显示 Vitascene：

- **Navigation bar:** 按通常工作顺序排列的页面。
- **Tree view:** 以树形显示当前特效的所有组成部分。

在导航底部进行切换。

+ [*A.1* 区域](#A.1)
+ [*A.2* 后退与前进](#A.2)


## <a name="A.1"></a> *A.1* 区域

| 区域 | 用途 |
|---|---|
| **Filter Presets** | 选择预设（在转场中为转场预设） |
| **Video A** / **Video B** | 特效的来源；在视频编辑软件中为片段的视频 |
| **Filter** | 特效本身的滑块，参见 [*B*](#B) |
| **Color Adjustment** | 亮度、对比度、饱和度、色调、伽玛 |
| **Preview** | 生成计算好的预览，参见 [*C.3*](#C.3) |
| **Export** | 输出动画或单帧图像，参见 [*E.2*](#E.2) |
| **Settings** | 参见 [*E.3*](#E.3) |
| **Recently opened projects** | 打开以前的项目 |


## <a name="A.2"></a> *A.2* 后退与前进

与网页浏览器一样，用 **Back** 和 **Next** 在最近访问的页面之间跳转。两个命令都在 **Extras** 菜单中。


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* 调整特效

![](./m/ui-b.png "预设与滑块")

上方是预设，下方是所选特效的滑块。每个预设都是一个完整的特效，滑块用于修改它。

+ [*B.1* 选择预设](#B.1)
+ [*B.2* 使用滑块](#B.2)
+ [*B.3* 来源：Video A 和 Video B](#B.3)
+ [*B.4* 色彩校正](#B.4)
+ [*B.5* 暂停特效](#B.5)


## <a name="B.1"></a> *B.1* 选择预设

- 用上方的列表选择分组，例如 **Film Look** 或 **Sparkle**。旁边的箭头可返回上一级分组。
- 单击缩略图即可应用预设。所选预设带有彩色边框。
- 搜索框可按名称查找预设。
- 右上角的按钮用于选择列表的显示方式（大图标、小图标、列表）。

> :bulb: 预设下方有 **Specialisation** 滑块。它汇集了所选预设最重要的调节项，无需切换页面。


## <a name="B.2"></a> *B.2* 使用滑块

![](./m/slider.png "带有最小值、初始值和最大值按钮的滑块")

除滑块外，每个调节项还有三个按钮和一个数值框：

- **拖动滑块:** 粗略修改数值。
- **左右按钮:** 跳到常用的最小值或最大值。
- **中间按钮（例如“0 %”或“neutral”）:** 恢复为初始值。
- **数值框:** 精确输入数值；旁边的小箭头可逐步修改。

打开 **Keyframes** 时，每次修改都会在当前时间点创建一个关键帧（参见 [*D.3*](#D.3)）。


## <a name="B.3"></a> *B.3* 来源：Video A 和 Video B

在视频编辑软件中，**Video A** 是应用了滤镜的片段。在转场中，**Video A** 是第一个片段，**Video B** 是第二个片段。通常无需在此设置。

在 **Type of fill** 中，可以用单色（**single-colour**）或 **Image / animation** 代替视频，例如为标志添加特效。


## <a name="B.4"></a> *B.4* 色彩校正

用 **Brightness**、**Contrast**、**Saturation**、**Hue** 和 **Gamma** 使结果与视频相匹配。中间的 **neutral** 按钮可重置各项数值。


## <a name="B.5"></a> *B.5* 暂停特效

按住预览上方的 **Suspend Effect** 按钮，即可查看没有特效的视频。这样可以快速对比前后效果。


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* 预览

![](./m/ui-c.png "预览")

预览显示当前时间点的结果。上方显示时间位置和所选预设的名称。

+ [*C.1* 显示大小](#C.1)
+ [*C.2* 显示质量](#C.2)
+ [*C.3* 计算好的预览](#C.3)


## <a name="C.1"></a> *C.1* 显示大小

工具栏中的百分比框（例如 **50%**）决定画面的显示大小。也可以用 <kbd>+</kbd> 和 <kbd>-</kbd> 修改大小。


## <a name="C.2"></a> *C.2* 显示质量

在 **Display** 菜单中可选择 **slow - fast**、**Medium**、**Good** 和 **high quality - final result**。较低的质量可使预览更流畅，但不影响视频编辑软件中的最终结果。


## <a name="C.3"></a> *C.3* 计算好的预览

如果特效太复杂而无法流畅播放，可在导航的 **Preview** 中计算预览动画。之后它会以全速播放。


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* 时间线与关键帧

![](./m/ui-d.png "播放与时间线")

+ [*D.1* 播放](#D.1)
+ [*D.2* 时间线](#D.2)
+ [*D.3* 关键帧](#D.3)


## <a name="D.1"></a> *D.1* 播放

中间的按钮开始和停止播放，外侧两个按钮跳到开头或结尾。下方一行显示当前位置、实际帧率和播放范围，例如“Play: 1.43 (46 fps) 0.0 至 2.0”。


## <a name="D.2"></a> *D.2* 时间线

时间线代表特效的长度。红色竖线是时间光标，拖动它可选择时间点。两端的两个标记限定播放范围。

> :exclamation: 在视频编辑软件中，长度由片段或转场决定，无法在 Vitascene 中修改。


## <a name="D.3"></a> *D.3* 关键帧

使用关键帧可以让特效随时间变化。

- **打开:** 时间线下方的 **Keyframes** 复选框。
- **设置:** 将时间光标放到所需时间点，然后修改调节项。关键帧以菱形显示在时间线上。
- **修改:** 将时间光标放到关键帧上，然后调整调节项。
- **删除:** 将时间光标放到关键帧上，然后按 <kbd>Del</kbd>。

两个关键帧之间的数值由 Vitascene 自动计算，因此特效会平滑变化。关闭 **Keyframes** 时，每次修改都作用于整个时长。

实例教程 [*W.2*](#workshop-keyframes) 逐步演示了一个示例。


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* 项目与设置

![](./m/ui-e.png "菜单栏和工具栏")

+ [*E.1* 项目](#E.1)
+ [*E.2* 导出](#E.2)
+ [*E.3* 设置](#E.3)
+ [*E.4* 撤销与重做](#E.4)


## <a name="E.1"></a> *E.1* 项目

在视频编辑软件中，Vitascene 将设置保存在片段中。只有在想保存或传递特效时，才需要单独的项目。命令位于 **File** 菜单和工具栏中：

| 命令 | 作用 |
|---|---|
| **New project** | 从空白特效开始 |
| **Open ...** | 载入已保存的 Vitascene 项目 |
| **Save** / **Save as ...** | 保存项目 |
| **Append project ...** | 在末尾追加另一个项目 |
| **back to the editing program** | 保存并返回视频编辑软件（<kbd>F12</kbd>） |


## <a name="E.2"></a> *E.2* 导出

在 **Export** 中，可以将特效输出为 **Animation**（视频文件）或 **Single frames**（图像序列）。当需要在视频编辑软件之外使用特效时（例如作为背景）很有用。作为插件正常使用时由视频编辑软件渲染，无需导出。


## <a name="E.3"></a> *E.3* 设置

### <a name="E.3.1"></a> *E.3.1* 图像和动画的搜索路径

项目中不包含所用的图像和动画本身，只保存它们的路径。在另一台电脑上打开项目时，Vitascene 会在此处列出的文件夹中查找缺失的文件。用 **New** 添加文件夹，用 **Remove** 删除文件夹。

> :exclamation: 不会搜索子文件夹。


## <a name="E.4"></a> *E.4* 撤销与重做

<kbd>Ctrl</kbd>+<kbd>Z</kbd> 撤销上一步；**Edit** 菜单中的 **Redo** 可恢复。


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* 在视频编辑软件中使用 Vitascene

在所有视频编辑软件中，Vitascene 的使用方式都相同：

1. 将 Vitascene **滤镜** 应用到片段上，或将 Vitascene **转场** 放到两个片段之间。
2. 从特效设置中打开 Vitascene。
3. 选择并调整预设。
4. 按 <kbd>F12</kbd> 返回。设置会保存在片段中。

以下各节说明各项目的位置。

+ [*F.1* Adobe Premiere Pro](#F.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X 和 Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* 显卡](#F.8)

> :bulb: 支持的软件版本请参见 [按视频编辑软件分类的插件](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html) 一览。

操作步骤处处相同，只有窗口和菜单的名称不同，这些名称列在各软件的表格中。

**作为滤镜**

![](./m/f-filter.png "作为滤镜的 Vitascene")

1. 在软件的特效窗口中打开分组（表格中的 **位置**）。
2. 将 **Vitascene** 拖到片段上（**添加**）。
3. 在特效设置中打开 Vitascene 窗口（**打开**）。

**作为转场**

![](./m/f-transition.png "作为转场的 Vitascene")

1. 在特效窗口中打开转场分组。
2. 将 **Vitascene** 拖到两个片段之间。
3. 在转场设置中打开 Vitascene 窗口。

> :exclamation: 在 DaVinci Resolve 中，第 2 步请选择 **Open FX** › **proDAD** 下的特效 **Vitascene v6**（参见 [*F.4*](#F.4)）。在 Wondershare Filmora 中没有第 3 步，每个预设都是一个单独的特效（参见 [*F.6*](#F.6)）。

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


## <a name="F.1"></a> *F.1* Adobe Premiere Pro

产品信息：[proDAD for Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

| | 滤镜 | 转场 |
|---|---|---|
| 位置 | **Effects** › **Video Effects** › **proDAD** | **Effects** › **Video Transitions** › **proDAD** |
| 添加 | 拖到片段上 | 拖到两个片段之间 |
| 打开 | **Effect Controls** › Vitascene › **Setup** | 单击转场 › **Effect Controls** › **Custom** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

产品信息：[proDAD for EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | 滤镜 | 转场 |
|---|---|---|
| 位置 | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| 添加 | 拖到片段上 | 拖到两个片段之间 |
| 打开 | 双击 **Information palette** 中的条目 | 双击 **Information palette** 中的条目 |


在 Vitascene 中的每次修改都会立即显示在 EDIUS 的预览中。


## <a name="F.3"></a> *F.3* MAGIX Video Pro X 和 Video deluxe

产品信息：[proDAD for MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | 滤镜 | 转场 |
|---|---|---|
| 位置 | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| 添加 | 选中片段，然后单击 **Vitascene** | 拖到两个重叠片段的过渡处 |
| 打开 | 直接启动 | 右键单击转场 › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

产品信息：[proDAD for DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

在 Resolve 中使用特效 **Vitascene v6**。单击 **Edit...** 打开 Vitascene 窗口，在其中选择并调整预设。

| | 滤镜 | 转场 |
|---|---|---|
| 位置 | **Edit** 页面 › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | **Edit** 页面 › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| 添加 | 拖到片段上 | 拖到两个片段之间的剪切点（先缩短片段，留出转场素材） |
| 打开 | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | 单击转场 › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

在选择预设之前，Resolve 会显示棋盘格图案。按 <kbd>F12</kbd>，或关闭 Vitascene 窗口并在询问时选择 **Yes**，即可返回 Resolve。

> :bulb: **Vitascene Instant-FX:** 通过另一个安装程序，可以将 Vitascene 另外安装为现成特效合集。此时每个预设都显示为单独的条目，分布在 51 个分组中，例如 **Vitascene Film Look FX / Film Look**，并带有后缀“-- Vitascene”。这些特效按原样应用，没有 **Edit...** 按钮。
>
> 如果两者都已安装，可调整的 Vitascene 始终位于 **Open FX** › **proDAD** › **Vitascene v6**。以“Vitascene”开头的分组属于 Instant-FX。产品信息：[Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

产品信息：[proDAD for VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | 滤镜 | 转场 |
|---|---|---|
| 位置 | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| 添加 | 拖到片段上 | 拖到两个重叠片段之间 |
| 选择预设 | 在 **Video Event FX** 窗口的预设列表中 | 在转场窗口的预设列表中 |


每个分组对应一个条目，例如 **Vitascene Film Look**。分组中的各个预设在 VEGAS 中作为预设选择。


## <a name="F.6"></a> *F.6* Wondershare Filmora

每个预设都显示为单独的特效，按特效包和分组排列。这里的预设同样按原样应用，不会打开 Vitascene 窗口。

| | 滤镜 | 转场 |
|---|---|---|
| 位置 | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| 添加 | 拖到片段上 | 拖到两个片段之间 |


> :exclamation: 要在显卡上快速计算，必须在 Filmora 中打开 **Use GPU**。


## <a name="F.7"></a> *F.7* Pinnacle Studio

产品信息：[proDAD for Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | 滤镜 | 转场 |
|---|---|---|
| 位置 | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| 添加 | 拖到片段上 | 拖到片段末尾 |
| 打开 | 双击片段中的洋红色线条 › **Edit** | 右键单击转场 › **Transition effects** › **Edit** › **Edit** |


从 Vitascene 返回后，在 Studio 的对话框中单击 **OK** 确认。


## <a name="F.8"></a> *F.8* 显卡

Vitascene 始终在显卡上计算。画面是否还直接在显卡上与软件交换，取决于软件及其设置：

| 视频编辑软件 | 快速路径 |
|---|---|
| Adobe Premiere Pro | 渲染器 **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | GPU 处理 **CUDA** 或 **OpenCL** |
| MAGIX | 自动 |
| Wondershare Filmora | 打开 **Use GPU** |
| VEGAS Pro、EDIUS、Pinnacle Studio | 通过内存交换 |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* 帮助、信息、更新

**Help** 菜单中包含：

| 命令 | 作用 |
|---|---|
| **Manual ...** | 打开本手册（<kbd>F1</kbd>） |
| **About Vitascene ...** | 显示版本和许可证 |
| **Activate...** / **Import licence file ...** | 解锁 Vitascene |
| **Service update ...** | 检查新版本 |
| **In case of problems, please send us an E-mail...** | 准备技术支持请求 |
| **Open Vitascene homepage...** | 技巧、常见问题和新闻 |

网上资源：

- 常见问题：[https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- 手册与教程：[https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- 联系技术支持：[https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* 快捷键

| 按键 | 作用 | 参见 |
|:---|:---|:---|
| <kbd>F12</kbd> | 保存并返回视频编辑软件 | [*F*](#F) |
| <kbd>F1</kbd> | 打开手册 | [*G*](#G) |
| <kbd>空格</kbd> | 开始和停止播放 | [*D.1*](#D.1) |
| <kbd>Del</kbd> | 删除时间光标处的关键帧 | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | 放大 / 缩小预览 | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | 撤销 | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | 保存项目 | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | 打开项目 | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | 退出 | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* 特效包

Vitascene 6 包含 20 个特效包，共 1,972 个预设：294 个滤镜和 1,678 个转场。

### 滤镜

| 特效包 | 预设数 | 内容 |
|---|---:|---|
| Film Look FX | 63 | 电影风格、极端风格和老电影 |
| Art Look FX | 43 | 着色电影风格、艺术与对比风格 |
| Defocus/Blur FX | 15 | 模糊与散景 |
| Photo Frame FX | 36 | 相框、遮罩和画中画 |
| Lights/Reflections FX | 44 | 光线、闪光、星光、聚光灯 |
| Text/Logo FX | 74 | 用于文字和标志的光线、光效、阴影、光环和斜面 |
| View FX | 19 | 玻璃、污渍和移轴 |

### 转场

| 特效包 | 预设数 | 内容 |
|---|---:|---|
| Text | 48 | 带文字效果的转场 |
| Only IN/OUT | 172 | 仅用于淡入或淡出的特效 |
| Defocus and Blur | 25 | 带模糊和散景的柔和转场 |
| Glitch | 316 | 数字故障 |
| Seamless | 671 | 带运动的无缝转场 |
| Spectral | 153 | 色谱和光的折射 |
| Ripples | 43 | 波纹和圆环 |
| Lights and Reflections | 68 | 闪粉、闪光、光效和光线 |
| Glow | 37 | 发光擦除 |
| Fire and Ice | 33 | 燃烧、冰霜、彩虹 |
| Misc | 31 | 形状、径向及其他 |
| Classics | 24 | 经典转场 |
| Stripe | 57 | 条纹、砖块、回声、扇形、翻页、轨迹 |


<div style="page-break-after: always;"></div>

## *X.3* <a name="prodad"></a> 关于 proDAD

proDAD 自 1990 年起开发视频特效和视频编辑软件，产品包括 Mercalli（防抖）、Heroglyph（字幕）和 Vitascene（光效与画面特效）。这些产品既可独立运行，也可作为插件在众多视频编辑软件中使用。

![proDAD Logo](./m/prodad.png "proDAD Logo")

### <a name="contact"></a> 联系方式

- 电子邮件：[support@prodad.com](mailto:support@prodad.com)
- 电话：+49 (0)7462 9459 0
- 地址：proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Germany
- 网站：[www.proDAD.com](https://www.prodad.com)
- 联系表单：[https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> 版权

Copyright proDAD GmbH. 保留所有权利。

安装即表示您接受安装程序显示的许可协议。文中提及的所有产品和品牌均为其各自所有者的商标。本手册经过精心编写，但无法完全排除错误。保留技术和外观变更的权利。

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Germany * HRB 1077
