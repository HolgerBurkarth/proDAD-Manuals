<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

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

Vitascene 是一套光效与视频特效软件。它可以作为独立程序运行，也可以作为插件在许多视频编辑软件中使用，例如 Adobe Premiere Pro、DaVinci Resolve、EDIUS、MAGIX 和 VEGAS Pro。Vitascene 可以作为 **滤镜** 应用到片段上，也可以作为 **转场** 放在两个片段之间。

软件提供近 2,000 个现成的预设：电影风格、模糊与散景、光线与高光、带 Alpha 通道的文字与图形特效，以及数百种转场，从划像、缩放和扭曲到 300 多种故障 (Glitch) 特效。亮度、对比和色彩都可以调整，并可用关键帧随时间控制。Vitascene 在显卡上运算，即使在最高 8K 的高分辨率下也能实时显示预览。

使用方法很简单：选择预设，按需调整，完成。

产品页面：[https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Vitascene 6 产品页面上线后更换链接。介绍依据 V5 PRO 页面 (2026-12-18)。 -->

---

**软件开发者：** Holger Burkarth<br>
**手册作者：** Holger Burkarth。本文档在 AI 的协助下编写。<br>
**Holger Burkarth 的网络信息：** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: 加入 Holger 的 LinkedIn 链接。 -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> 目录

+ [*p.2* 关于 proDAD](#prodad)
+ [*p.3* 联系方式与法律信息](#contact)
+ [*p.4* Vitascene 6 新功能](#new-features)
+ [*p.5* 系统要求](#system-requirements)
+ [*p.6* 安装](#installation)
+ [*p.7* 激活与授权](#activation)
+ [*p.8* 主界面](#MainUI)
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


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> 关于 proDAD

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD 是一家德国公司，专门开发和销售高品质的视频与图像编辑软件。自 1990 年成立以来，proDAD 已成为视频编辑创新解决方案的知名供应商。

proDAD 将数字图像与视频技术的经验与自有的软件开发结合。产品提供优化、编辑和设计视频与图像的工具：特效、滤镜、防震等。它们操作简单、性能出色、品质优异，适合初学者，也适合专业人士。

重点之一是视频防震。proDAD 开发了多项专利技术，能有效减少晃动，带来稳定、专业的画面。许多电影、电视和运动领域的专业人士都在使用这项技术。

proDAD 与主要的视频编辑软件厂商密切合作。产品可作为独立程序使用，也能以插件的形式无缝集成到现有的视频编辑软件中。全球的视频剪辑师、电影制作人、YouTuber 及其他创作者都用它们制作令人印象深刻的视频。


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> 联系方式与法律信息

### 联系信息

proDAD 乐意回答您关于本程序的所有问题。

- **电子邮件：** [support@prodad.com](mailto:support@prodad.com)
- **电话：** +49 (0)7462 9459 0
- **邮寄地址：** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Germany
- **网站：** [www.proDAD.com](https://www.prodad.com)
- **联系表单：** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> 授权与版权信息

**Vitascene** 是由 proDAD GmbH 开发和销售的专有软件产品。Copyright © 2027 proDAD GmbH. 版权所有。软件的使用受 proDAD GmbH 授权条款约束。文中提及的所有产品和品牌均为其各自所有者的商标。

### 授权协议

- **安装：** 安装本软件即表示您同意版权条款、授权协议和授权进程。
- **使用：** proDAD GmbH 授予您在一台电脑上按预期用途使用本产品的权利。
- **责任：** 任何索赔的责任范围仅限于更换产品或产品的购买价格。proDAD GmbH 及其授权方对因无法使用本产品而造成的损失不承担责任。
- **文档：** 本手册经过精心编写；但 proDAD 对不正确的说明或信息所造成的后果不承担责任。保留技术和外观变更的权利。

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Germany * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Vitascene 6 新功能

与 Vitascene 5 相比，变化主要在内部：

- **借助显卡更快:** Vitascene 现在使用 Direct3D 11 进行计算。只要视频编辑软件支持，画面就直接在显卡上交换（例如 Adobe Premiere Pro 中的 CUDA，DaVinci Resolve 中的 OpenCL 或 CUDA）。预览和导出因此明显加快。
- **更高的色彩深度:** 在 Premiere Pro、DaVinci Resolve 和 VEGAS Pro 中，Vitascene 也能以 32 位浮点处理画面。
- **新增视频编辑软件:** Vitascene 现在也支持 Wondershare Filmora 以及常用软件的最新版本（参见 [*F* 在视频编辑软件中使用 Vitascene](#F)）。
- **直接在 Premiere Pro 中使用预设：** 全部 1,972 个预设都在 Premiere Pro 的 Effects 面板中的 **Presets** › **Vitascene** 下，每个都附有预览图 (参见 [*F.1.1*](#F.1.1))。
- **全新界面:** 深色、更简洁的设计，新图标，以及预设搜索。

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.5* <a name="system-requirements"></a> 系统要求

- Windows 10 或 11，64 位
- 支持 Direct3D 11 的显卡
- 一款受支持的视频编辑软件（参见 [*F*](#F)）

最新信息请见产品页面：[Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

## *p.6* <a name="installation"></a> 安装

安装程序会安装 Vitascene，并为找到的所有视频编辑软件设置插件。之后请重新启动视频编辑软件，让它找到 Vitascene 特效。

- 试用版：[https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- 从旧版本升级：[https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> 激活与授权

### <a name="activation-steps"></a> 激活 Vitascene

购买后，您会收到一组激活码 (序列号)，电子交付时以电子邮件寄送。激活 Vitascene 的步骤：

> 1. 启动 Vitascene，可以作为独立程序，也可以从视频编辑软件作为插件启动。

> 2. 在 **说明** 菜单中选择 **启用...**。

![含有“启用”命令的“说明”菜单](./m/activate-menu.png)

> 3. 输入激活码，然后点击 **启用**。

> :exclamation: 激活时电脑需要连上互联网。如果失败，请检查激活码和安全性设置 (例如防火墙)，然后再试一次。

一组激活码适用于独立程序和所有插件，并在一台电脑上有效。若要将 Vitascene 移到另一台电脑，请在您的客户账户中重置激活 (见下文)，然后在新电脑上用同一组激活码激活 Vitascene。

### <a name="account"></a> prodad.com 客户账户

请在 [www.prodad.com](https://www.prodad.com) 使用购买时的电子邮件地址创建客户账户，并通过确认邮件中的链接确认账户。之后您可以在右上角的 **我的账户** › **我的购买记录** 中找到：

- 所有已购买的产品及其激活码，
- 每组激活码旁的 **重置激活** 按钮。这样激活码就会再次可用，例如用于新电脑或重新安装的电脑。

- 创建并确认账户：[https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- 自行重置激活：[https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- 遗失激活码：[https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

如果您从技术支持收到授权档，请通过 **说明** › **汇入授权档 ...** 加载。

<!-- TODO: 检查 6.0 的激活对话框。 -->

### <a name="demo-mode"></a> 如何辨识试用版

未激活时，Vitascene 以试用版运行。可以试用所有特效，但视频编辑软件中的结果带有水印。您可以通过以下几点辨识试用版：

- **标题栏：** 程序名称后面显示 **[ 未注册 ]**。
- **信息窗口：** 在 **说明** › **关于 Vitascene...** 中，授权人姓名的位置显示 **尚未注册程序 !**。
- 预览和导出的视频中有 **水印**。

激活后，这些提示会消失。

### <a name="licenses"></a> 授权：Full 与 LE

| | Full | LE |
|---|---|---|
| 预设 | 全部 1,972 个 (294 个滤镜，1,678 个转场) | 部分 (Vitascene 5：超过 320 个) |
| 独立程序与插件 | 是 | 是 |
| DaVinci Resolve：具有独立窗口的 Vitascene，预设可调整 | 是 | 否 |

价格和确切内容请见 [产品页面](https://www.prodad.com/VitaScene-V5-PRO-103685.html)。您购买的授权和激活码可在 [客户账户](#account) 中查看。

### <a name="vitascene-ofx"></a> Vitascene 与 Vitascene OFX

除了 Vitascene (Full 和 LE)，还有一个适用于 DaVinci Resolve 和 VEGAS Pro 的独立产品 **Vitascene OFX**。它需要另外购买和安装。

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| 内容 | 一个打开 Vitascene 窗口的特效，在窗口中选择并调整预设 | 每个预设都是视频编辑软件中独立的现成特效 (Resolve 中有 51 个组) |
| 调整 | 预设可自由调整，支持关键帧 | 只有视频编辑软件的设置，没有 Vitascene 窗口 |
| 独立程序 | 是 | 否 |
| 视频编辑软件 | [*F*](#F) 章中的全部 | DaVinci Resolve、VEGAS Pro |
| 产品页面 | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

本手册介绍的是 Vitascene。Vitascene OFX 的现成特效 (也称为“Instant-FX”) 不在本手册范围内。


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> 主界面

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

> :bulb: 在 Premiere Pro 中更快：直接从 **Presets** › **Vitascene** 将预设拖动到片段上 (参见 [*F.1.1*](#F.1.1))。

> 1. 将特效 **Vitascene** 从视频特效（**proDAD** 文件夹）拖到时间线上的片段上。

> 2. 用片段特效设置中的按钮打开 Vitascene。

> 3. 在预设列表顶部选择一个分组，例如 **Film Look**。单击缩略图，特效立即显示在 [*C* 预览](#C) 中。

![](./m/workshop-quickstart-2.png "选择预设")

> :bulb: 预设上方的搜索框可以按名称查找特效，例如“Heart”。

> 4. 按需调整特效，例如亮度或强度（参见 [*B* 调整特效](#B)）。

> 5. 按 <kbd>F12</kbd> 或单击 **回到编辑程式** 按钮返回。Vitascene 会自动将设置保存到片段中。

![](./m/workshop-quickstart-3.png "返回视频编辑软件")

以后要修改特效时，从片段的特效设置中再次打开 Vitascene 即可。


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* 用关键帧为滤镜制作动画

特效不必在整个时长内保持不变。使用关键帧，可以让它例如慢慢出现。示例：文字后方逐渐增强的光线（**Rays**）。

> 1. 将 Vitascene 应用到片段，并从分组 **Text/Logo + Rays** 中选择一个预设（参见 [*W.1*](#workshop-quick-start)）。

> 2. 在时间线下方打开 **主画格**。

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

- **导览列:** 按通常工作顺序排列的页面。
- **树状检视:** 以树形显示当前特效的所有组成部分。

在导航底部进行切换。

+ [*A.1* 区域](#A.1)
+ [*A.2* 后退与前进](#A.2)


## <a name="A.1"></a> *A.1* 区域

| 区域 | 用途 |
|---|---|
| **滤镜 - 预设项目** | 选择预设（在转场中为转场预设） |
| **视频 A** / **视频 B** | 特效的来源；在视频编辑软件中为片段的视频 |
| **滤镜** | 特效本身的滑块，参见 [*B*](#B) |
| **颜色调整** | 亮度、对比度、饱和度、色调、伽玛 |
| **预览** | 生成计算好的预览，参见 [*C.3*](#C.3) |
| **汇出** | 输出动画或单帧图像，参见 [*E.2*](#E.2) |
| **设定** | 参见 [*E.3*](#E.3) |
| **最近打开的项目** | 打开以前的项目 |


## <a name="A.2"></a> *A.2* 后退与前进

与网页浏览器一样，用 **上一步** 和 **下一步** 在最近访问的页面之间跳转。两个命令都在 **其他功能** 菜单中。


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* 调整特效

![](./m/ui-b.png "预设与滑块")

上方是预设，下方是所选特效的滑块。每个预设都是一个完整的特效，滑块用于修改它。

+ [*B.1* 选择预设](#B.1)
+ [*B.2* 使用滑块](#B.2)
+ [*B.3* 来源：视频 A 和 视频 B](#B.3)
+ [*B.4* 色彩校正](#B.4)
+ [*B.5* 暂停特效](#B.5)


## <a name="B.1"></a> *B.1* 选择预设

- 用上方的列表选择分组，例如 **Film Look** 或 **Sparkle**。旁边的箭头可返回上一级分组。
- 单击缩略图即可应用预设。所选预设带有彩色边框。
- 搜索框可按名称查找预设。
- 右上角的按钮用于选择列表的显示方式（大图标、小图标、列表）。

> :bulb: 预设下方有 **特殊化** 滑块。它汇集了所选预设最重要的调节项，无需切换页面。


## <a name="B.2"></a> *B.2* 使用滑块

![](./m/slider.png "带有最小值、初始值和最大值按钮的滑块")

除滑块外，每个调节项还有三个按钮和一个数值框：

- **拖动滑块:** 粗略修改数值。
- **左右按钮:** 跳到常用的最小值或最大值。
- **中间按钮（例如“0 %”或“中性”）:** 恢复为初始值。
- **数值框:** 精确输入数值；旁边的小箭头可逐步修改。

打开 **主画格** 时，每次修改都会在当前时间点创建一个关键帧（参见 [*D.3*](#D.3)）。


## <a name="B.3"></a> *B.3* 来源：视频 A 和 视频 B

在视频编辑软件中，**视频 A** 是应用了滤镜的片段。在转场中，**视频 A** 是第一个片段，**视频 B** 是第二个片段。通常无需在此设置。

在 **填满类型** 中，可以用单色（**单色**）或 **影像 / 动画** 代替视频，例如为标志添加特效。


## <a name="B.4"></a> *B.4* 色彩校正

用 **亮度**、**对比度**、**饱和度**、**色相** 和 **Gamma 值** 使结果与视频相匹配。中间的 **中性** 按钮可重置各项数值。


## <a name="B.5"></a> *B.5* 暂停特效

按住预览上方的 **暂停特效** 按钮，即可查看没有特效的视频。这样可以快速对比前后效果。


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

在 **检视** 菜单中可选择 **慢 - 快**、**中**、**佳** 和 **高品质 - 最终结果**。较低的质量可使预览更流畅，但不影响视频编辑软件中的最终结果。


## <a name="C.3"></a> *C.3* 计算好的预览

如果特效太复杂而无法流畅播放，可在导航的 **预览** 中计算预览动画。之后它会以全速播放。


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

- **打开:** 时间线下方的 **主画格** 复选框。
- **设置:** 将时间光标放到所需时间点，然后修改调节项。关键帧以菱形显示在时间线上。
- **修改:** 将时间光标放到关键帧上，然后调整调节项。
- **删除:** 将时间光标放到关键帧上，然后按 <kbd>Del</kbd>。

两个关键帧之间的数值由 Vitascene 自动计算，因此特效会平滑变化。关闭 **主画格** 时，每次修改都作用于整个时长。

实例教程 [*W.2*](#workshop-keyframes) 逐步演示了一个示例。


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* 项目与设置

![](./m/ui-e.png "菜单栏和工具栏")

+ [*E.1* 项目](#E.1)
+ [*E.2* 导出](#E.2)
+ [*E.3* 设置](#E.3)
+ [*E.4* 撤销与重做](#E.4)


## <a name="E.1"></a> *E.1* 项目

在视频编辑软件中，Vitascene 将设置保存在片段中。只有在想保存或传递特效时，才需要单独的项目。命令位于 **档案** 菜单和工具栏中：

| 命令 | 作用 |
|---|---|
| **开新专案** | 从空白特效开始 |
| **开启 ...** | 载入已保存的 Vitascene 项目 |
| **储存** / **另存新档 ...** | 保存项目 |
| **附加专案 ...** | 在末尾追加另一个项目 |
| **回到编辑程式** | 保存并返回视频编辑软件（<kbd>F12</kbd>） |


## <a name="E.2"></a> *E.2* 导出

在 **汇出** 中，可以将特效输出为 **动画**（视频文件）或 **单画格**（图像序列）。当需要在视频编辑软件之外使用特效时（例如作为背景）很有用。作为插件正常使用时由视频编辑软件渲染，无需导出。


## <a name="E.3"></a> *E.3* 设置

### <a name="E.3.1"></a> *E.3.1* 图像和动画的搜索路径

项目中不包含所用的图像和动画本身，只保存它们的路径。在另一台电脑上打开项目时，Vitascene 会在此处列出的文件夹中查找缺失的文件。用 **新增** 添加文件夹，用 **移除** 删除文件夹。

> :exclamation: 不会搜索子文件夹。


## <a name="E.4"></a> *E.4* 撤销与重做

<kbd>Ctrl</kbd>+<kbd>Z</kbd> 撤销上一步；**编辑** 菜单中的 **取消复原** 可恢复。


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* 在视频编辑软件中使用 Vitascene

在所有视频编辑软件中，Vitascene 的使用方式都相同：

1. 将 Vitascene **滤镜** 应用到片段上，或将 Vitascene **转场** 放到两个片段之间。
2. 从特效设置中打开 Vitascene。
3. 选择并调整预设。
4. 按 <kbd>F12</kbd> 返回。设置会保存在片段中。

以下各节说明各项目的位置。

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Effects 面板中的预设](#F.1.1)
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


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

产品信息：[proDAD for Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Effects 面板中的预设

在 Premiere Pro 中，您可以直接在 **Effects** 面板的 **Presets** › **Vitascene** 下找到所有 Vitascene 预设，每个都附有预览图。您可以马上看到预设的效果，只需拖动一次就能应用到片段上，不需要打开 Vitascene 窗口。

**滤镜预设**

![](./m/f-premiere-presets-filter.png "Premiere Pro 中的滤镜预设")

1. 在 **Effects** 面板中打开 **Presets** › **Vitascene** 文件夹。
2. 在 **Filters** 下打开一个组，例如 **Film Look**。
3. 将预设拖动到片段上。

<div style="page-break-after: always;"></div>

**转场预设**

![](./m/f-premiere-presets-transition.png "Premiere Pro 中的转场预设")

1. 在 **Effects** 面板中打开 **Presets** › **Vitascene** 文件夹。
2. 在 **Transitions** 下打开一个组，例如 **Glow Wipes**。
3. 将预设拖动到两个片段之间的剪辑点上。

这些文件夹对应 Vitascene 窗口中的组。滤镜预设会添加特效 **Vitascene**，转场预设会添加转场 **Vitascene Transition**。对于转场，您也可以直接在 **Effect Controls** 中切换组和预设。之后打开 Vitascene 窗口时 (参见 [*F.1.2*](#F.1.2))，所选的预设已经被选中，您可以接着调整。

> :bulb: 使用 **Effects** 面板上方的搜索框，也可以按名称找到预设，例如“Glow Wipe”。

### <a name="F.1.2"></a> *F.1.2* 插入并打开 Vitascene 特效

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

在 Resolve 中，Vitascene 的特效名称是 **Vitascene v6**。它是一个容器：按 **Edit...** 按钮打开 Vitascene 窗口，在其中选择并调整预设。

| | 滤镜 | 转场 |
|---|---|---|
| 位置 | **Edit** 页面 › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | **Edit** 页面 › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| 添加 | 拖到片段上 | 拖到两个片段之间的剪切点（先缩短片段，留出转场素材） |
| 打开 | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | 单击转场 › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

在选择预设之前，Resolve 会显示棋盘格图案。按 <kbd>F12</kbd>，或关闭 Vitascene 窗口并在询问时选择 **Yes**，即可返回 Resolve。

> :bulb: **Vitascene OFX 是独立产品。** 如果您也安装了它，会在 **Open FX** 中看到另外 51 个名称以“Vitascene”开头的群组，例如 **Vitascene Film Look FX / Film Look**。其中每个预设都是带有“-- Vitascene”后缀的现成特效，没有 Vitascene 窗口，也没有 **Edit...**。这些特效不属于 Vitascene Full 或 LE (参见 [Vitascene 与 Vitascene OFX](#vitascene-ofx))。
>
> 可调整的 Vitascene 一律位于 **Open FX** › **proDAD** › **Vitascene v6**。产品页面：[Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)、[Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html)、[proDAD for DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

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

**说明** 菜单中包含：

| 命令 | 作用 |
|---|---|
| **使用手册 ...** | 打开本手册（<kbd>F1</kbd>） |
| **关于 Vitascene...** | 显示版本和许可证 |
| **启用...** / **汇入授权档 ...** | 解锁 Vitascene |
| **服务更新 ...** | 检查新版本 |
| **如有问题，请传送电子邮件给我们 ...** | 准备技术支持请求 |
| **开启 Vitascene 首页 ...** | 技巧、常见问题和新闻 |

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
