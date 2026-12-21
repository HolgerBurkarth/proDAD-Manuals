<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md. Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/en.json).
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

![](./m/splash.png "proDAD Vitascene 6 splash screen")

Vitascene is software for light and video effects. It runs as a stand-alone program and as a plugin in many editing programs, such as Adobe Premiere Pro, DaVinci Resolve, EDIUS, MAGIX and VEGAS Pro. You apply Vitascene as a **filter** to a clip or as a **transition** between two clips.

Almost 2,000 ready-made presets are included: film looks, blur and bokeh, light rays and highlights, effects for text and graphics with alpha channel, and hundreds of transitions, from wipes, zooms and distortions to more than 300 glitch effects. Brightness, contrast and color can be adjusted and controlled over time with keyframes. Vitascene renders on the graphics card and shows the preview in real time, even at high resolutions up to 8K.

The workflow is simple: choose a preset, adjust it if needed, done.

Product page: [https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Switch the link to the Vitascene 6 product page once it exists. Introduction based on the V5 PRO page (as of 2026-12-18). -->

---

**Software developer:** Holger Burkarth<br>
**Author of the manual:** Holger Burkarth. This documentation was written with the help of AI.<br>
**Holger Burkarth online:** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: Add Holger's LinkedIn link. -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> Table of contents

+ [*p.2* About proDAD](#prodad)
+ [*p.3* Contact & legal information](#contact)
+ [*p.4* New in Vitascene 6](#new-features)
+ [*p.5* System requirements](#system-requirements)
+ [*p.6* Installation](#installation)
+ [*p.7* Activation and licenses](#activation)
+ [*p.8* Main user interface](#MainUI)
+ [*W* Workshops](#workshops)
+ [*A* Navigation](#A)
+ [*B* Adjusting the effect](#B)
+ [*C* Preview](#C)
+ [*D* Timeline and keyframes](#D)
+ [*E* Project and settings](#E)
+ [*F* Vitascene in the editing program](#F)
+ [*G* Help, info, updates](#G)
+ [*X.1* Keyboard shortcuts](#short-cuts)
+ [*X.2* Effect packages](#effect-packs)


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> About proDAD

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD is a German company that specializes in developing and distributing high-quality video and image editing software. Since its founding in 1990, proDAD has established itself as a provider of innovative solutions for video editing.

proDAD combines experience in digital image and video technology with its own software development. The products offer tools for optimizing, editing and designing videos and images: effects, filters, stabilization and more. They are known for easy operation, high performance and excellent quality, and are suitable for beginners and professionals alike.

One focus is video stabilization. proDAD has developed several patented techniques that effectively reduce shake and deliver a steady, professional image. Many professionals in film, television and sports use this technology.

proDAD works closely with leading manufacturers of editing programs. The products are available as stand-alone programs, but they also integrate seamlessly as plugins into existing editing programs. Video editors, filmmakers, YouTubers and other creators worldwide use them to create impressive videos.


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> Contact & legal information

### Contact information

We at proDAD are happy to answer any questions about our program.

- **E-mail:** [support@prodad.com](mailto:support@prodad.com)
- **Phone:** +49 (0)7462 9459 0
- **Postal address:** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Germany
- **Homepage:** [www.proDAD.com](https://www.prodad.com)
- **Contact form:** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> License and copyright information

**Vitascene** is a proprietary software product developed and distributed by proDAD GmbH. Copyright © 2027 proDAD GmbH. All rights reserved. Use of the software is subject to the license terms of proDAD GmbH. All products and brands mentioned are trademarks of their respective owners.

### License agreement

- **Installation:** By installing the software, you agree to the copyright terms, the license agreement and the licensing procedure.
- **Usage:** proDAD GmbH grants you the right to use this product for its intended purpose on one computer.
- **Liability:** The extent of liability for any claim is limited to the replacement or purchase price of the product. proDAD GmbH and its licensees are not liable for damages resulting from the inability to use this product.
- **Documentation:** This manual was prepared with the utmost care; however, proDAD assumes no responsibility for the consequences of incorrect statements or information. Subject to technical and visual changes.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Germany * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> New in Vitascene 6

Compared with Vitascene 5, most of the changes are under the hood:

- **Faster thanks to the graphics card:** Vitascene now renders with Direct3D 11. Where the editing program allows it, Vitascene exchanges images directly on the graphics card (e.g. CUDA in Adobe Premiere Pro, OpenCL or CUDA in DaVinci Resolve). Preview and export become much faster.
- **Higher color depth:** In Premiere Pro, DaVinci Resolve and VEGAS Pro, Vitascene also processes images in 32-bit floating point.
- **New editing programs:** Vitascene now also runs in Wondershare Filmora and in current versions of the well-known editing programs (see [*F* Vitascene in the editing program](#F)).
- **Presets right in Premiere Pro:** All 1,972 presets are available in the Premiere Pro Effects panel under **Presets** › **Vitascene**, each with a preview image (see [*F.1.1*](#F.1.1)).
- **Revised interface:** a dark, calmer design, new icons and a search in the presets.

<!-- TODO: Check whether the new interface (intui style, preset search) ships with 6.0 or later. -->


## *p.5* <a name="system-requirements"></a> System requirements

- Windows 10 or 11, 64-bit
- Graphics card with Direct3D 11
- One of the supported editing programs (see [*F*](#F))

Current details are on the product page: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Add minimum RAM and video memory. -->


## *p.6* <a name="installation"></a> Installation

Setup installs Vitascene and sets up the plugins for all editing programs it finds. Restart the editing program afterwards so that it finds the Vitascene effects.

- Demo version: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Upgrade from an older version: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> Activation and licenses

### <a name="activation-steps"></a> Activating Vitascene

After purchase you receive an activation code (serial number), by e-mail for electronic delivery. To unlock Vitascene:

> 1. Start Vitascene, as a stand-alone program or as a plugin from the editing program.

> 2. In the **Help** menu, choose **Activate...**.

![Help menu with the Activate item](./m/activate-menu.png)

> 3. Enter the activation code and click **Activate**.

> :exclamation: Activation requires an internet connection. If it fails, check the code and the security settings (e.g. firewall) and try again.

One activation code covers the stand-alone program and all plugins. It is active on one computer. If you want to move Vitascene to another computer, reset the activation in your customer account (see below) and activate Vitascene on the new computer with the same code.

### <a name="account"></a> Customer account on prodad.com

Create a customer account on [www.prodad.com](https://www.prodad.com), using the same e-mail address as for your purchase. Confirm the account via the link in the confirmation e-mail. Then, at the top right under **My account** › **My purchases**, you find:

- all purchased products with their activation codes,
- next to each code the **Reset activation** button. This frees the code again, for example for a new or newly set up computer.

- Create and confirm an account: [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- Reset the activation yourself: [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- Lost code: [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

If you have received a license file from support, load it via **Help** › **Import licence file ...**.

<!-- TODO: Check the 6.0 activation dialog (field and button labels; does it appear automatically on first start?). -->

### <a name="demo-mode"></a> Recognizing the demo version

Without activation, Vitascene runs as a demo version. You can try all effects, but the result in the editing program carries a watermark. You recognize the demo version by:

- **Title bar:** **[not registered]** follows the program name.
- **Info window:** Under **Help** › **About Vitascene ...** it says **The program has not been registered yet!** instead of your name as licensee.
- **Watermark** in the preview and in the exported video.

After activation these notes disappear.

### <a name="licenses"></a> Licenses: Full and LE

| | Full | LE |
|---|---|---|
| Presets | all 1,972 (294 filters, 1,678 transitions) | a selection (Vitascene 5: more than 320) |
| Stand-alone program and plugins | yes | yes |
| DaVinci Resolve: Vitascene with its own window, presets adjustable | yes | no |

Prices and the exact scope are on the [product page](https://www.prodad.com/VitaScene-V5-PRO-103685.html). You see your purchased licenses and codes in your [customer account](#account).

### <a name="vitascene-ofx"></a> Vitascene and Vitascene OFX

Besides Vitascene (Full and LE) there is a separate product, **Vitascene OFX**, for DaVinci Resolve and VEGAS Pro. It is purchased and installed separately.

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| What you get | one effect that opens the Vitascene window; there you choose and adjust the preset | every preset as its own ready-made effect in the editing program (51 groups in Resolve) |
| Adjusting | preset freely adjustable, with keyframes | only the settings of the editing program, no Vitascene window |
| Stand-alone program | yes | no |
| Editing programs | all in chapter [*F*](#F) | DaVinci Resolve, VEGAS Pro |
| Product page | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

This manual describes Vitascene. The ready-made effects of Vitascene OFX (also called "Instant-FX") are not part of it.

<!-- TODO: Ask Holger: scope of LE in 6.0 (number of presets, packages), behavior of presets not included (hidden or watermark/"SHOP"), upgrade path LE -> Full, Resolve Edit plugin with LE. -->


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> Main user interface

Vitascene opens from the editing program in its own window. The stand-alone version has the same interface.

![Main window](./m/mainui.png "Vitascene 6 main window with areas A to G")

+ [*A* Navigation](#A): choose areas and pages of Vitascene
+ [*B* Adjusting the effect](#B): choose presets and set sliders
+ [*C* Preview](#C): see the result
+ [*D* Timeline and keyframes](#D): play, choose a point in time, changes over time
+ [*E* Project and settings](#E): menu bar and toolbar
+ [*F* Vitascene in the editing program](#F): insert the effect and return
+ [*G* Help, info, updates](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Workshops

+ [*W.1* Quick start](#workshop-quick-start)
+ [*W.2* Animating a filter with keyframes](#workshop-keyframes)
+ [*W.3* Adjusting a transition](#workshop-transition)
+ [*W.4* Saving your own preset](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* Quick start

This is how you put a Vitascene filter on a clip. Adobe Premiere Pro serves as the example; in other editing programs you find the entries where chapter [*F*](#F) says.

> :exclamation: The workshops use the Vitascene window. In DaVinci Resolve, use the **Vitascene v6** effect for this (see [*F.4*](#F.4)). In Wondershare Filmora, you choose the presets directly in the editing program and do not adjust them further (see [*F.6*](#F.6)).

> :bulb: In Premiere Pro it is even faster: drag a preset straight from **Presets** › **Vitascene** onto the clip (see [*F.1.1*](#F.1.1)).

> 1. Drag the **Vitascene** effect from the video effects (folder **proDAD**) onto a clip in the timeline.


> 2. Open Vitascene with the button in the clip's effect controls.

> 3. At the top of the preset list, choose a group, e.g. **Film Look**. Clicking a thumbnail shows the effect immediately in the [*C* Preview](#C).

![](./m/workshop-quickstart-2.png "Choosing a preset")

> :bulb: Use the search field above the presets to find effects by name, e.g. "Heart".

> 4. Adjust the effect if needed, e.g. brightness or strength (see [*B* Adjusting the effect](#B)).

> 5. Return with <kbd>F12</kbd> or with the **back to the editing program** button. Vitascene automatically saves the settings in the clip.

![](./m/workshop-quickstart-3.png "Back to the editing program")

To change the effect later, open Vitascene again from the clip's effect controls.


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* Animating a filter with keyframes

An effect does not have to stay the same over its whole length. With keyframes you can, for example, fade it in slowly. Example: light rays (**Rays**) that grow stronger behind a title.

> 1. Apply Vitascene to the clip and choose a preset from the **Text/Logo + Rays** group (see [*W.1*](#workshop-quick-start)).

> 2. Switch on **Keyframes** below the timeline.

![](./m/workshop-keyframes-1.png "Switching on keyframes")

> 3. Put the time cursor at the start. Drag the slider for the intensity of the rays to a low value. Vitascene creates a keyframe there automatically.

> 4. Put the time cursor roughly in the middle and drag the same slider to a high value. A second keyframe is created.

![](./m/workshop-keyframes-2.png "Two keyframes in the timeline")

> 5. Play the effect (<kbd>Space</kbd> or the play button). The rays grow steadily stronger between the two keyframes.

> 6. Return to the editing program with <kbd>F12</kbd>.

> :bulb: To remove a keyframe, put the time cursor on it and press <kbd>Del</kbd>. More in [*D.3*](#D.3).


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* Adjusting a transition

> 1. Drag **Vitascene** from the editing program's transitions between two clips (see [*F*](#F)).

> 2. Open Vitascene from the transition's settings.

> 3. Choose a group from the **Transition Group**, e.g. **Shape Wipes**, and click a preset.

![](./m/workshop-transition-1.png "Choosing a transition preset")

> 4. Play the transition in the preview. In the timeline you see how clip A changes into clip B.

> 5. Change, for example, the color of the light or the softness of the edge with the sliders (see [*B*](#B)).

> 6. Return to the editing program with <kbd>F12</kbd>.

> :exclamation: The editing program determines the length of the transition. Change it there, not in Vitascene.


## <a name="workshop-own-preset"></a> *W.4* Saving your own preset

Once you have set up an effect the way you like it, save it as your own preset and reuse it in other clips.

> 1. Finish setting up the effect.

> 2. Save it in the preset list as a new preset and give it a name.

> 3. In another clip, you find the preset in the same list and apply it with one click.

<!-- TODO: Check the exact way to save your own preset in the new interface (button, folder, creating a group). -->


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Navigation

![](./m/ui-a.png "Navigation")

On the left side of the window you choose what you are working on. The navigation shows Vitascene either as:

- **Navigation bar:** the pages in the order you usually work through them.
- **Tree view:** all parts of the current effect as a tree.

You switch between them at the bottom of the navigation.

+ [*A.1* Areas](#A.1)
+ [*A.2* Back and Next](#A.2)


## <a name="A.1"></a> *A.1* Areas

| Area | Purpose |
|---|---|
| **Filter Presets** | Choose presets (in a transition, the transition presets) |
| **Video A** / **Video B** | Source of the effect; in the editing program, the clip's video |
| **Filter** | The sliders of the actual effect, see [*B*](#B) |
| **Color Adjustment** | Brightness, contrast, saturation, hue, gamma |
| **Preview** | Create a rendered preview, see [*C.3*](#C.3) |
| **Export** | Output an animation or single frames, see [*E.2*](#E.2) |
| **Settings** | See [*E.3*](#E.3) |
| **Recently opened projects** | Open an earlier project |

<!-- TODO: Check area names against the English 6.0 interface. -->


## <a name="A.2"></a> *A.2* Back and Next

As in a web browser, **Back** and **Next** jump between the pages you visited last. Both commands are in the **Extras** menu.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Adjusting the effect

![](./m/ui-b.png "Presets and sliders")

At the top you see the presets, below them the sliders of the chosen effect. Each preset is a complete effect; the sliders change it.

+ [*B.1* Choosing a preset](#B.1)
+ [*B.2* Using the sliders](#B.2)
+ [*B.3* Source: Video A and Video B](#B.3)
+ [*B.4* Color adjustment](#B.4)
+ [*B.5* Suspending the effect](#B.5)


## <a name="B.1"></a> *B.1* Choosing a preset

- Use the list at the top to choose a group, e.g. **Film Look** or **Sparkle**. The arrow next to it takes you to the parent group.
- Clicking a thumbnail applies the preset. The chosen preset has a colored frame.
- The search field finds presets by name.
- Use the button at the top right to choose the list view (large or small icons, list).

> :bulb: Below the presets there is a **Specialisation** slider. It gathers the most important sliders of the chosen preset in one place, so you do not need to change pages.

<!-- TODO: Check the "Specialisation" slider in 6.0; remove if necessary. -->


## <a name="B.2"></a> *B.2* Using the sliders

![](./m/slider.png "Slider with fields for minimum, default and maximum")

Next to the slider, each control has three buttons and a number field:

- **Drag the slider:** change the value roughly.
- **Left and right button:** jump to the smallest or largest usual value.
- **Middle button (e.g. "0 %" or "neutral"):** resets the slider to its default value.
- **Number field:** type the exact value; the small arrows next to it change it step by step.

If **Keyframes** is switched on, every change creates a keyframe at the current point in time (see [*D.3*](#D.3)).


## <a name="B.3"></a> *B.3* Source: Video A and Video B

In the editing program, **Video A** is the clip the filter is on. In a transition, **Video A** is the first and **Video B** the second clip. Usually you do not need to set anything here.

Under **Type of fill** you can use a **single-colour** fill or an **Image / animation** instead of the video, e.g. to give a logo an effect.


## <a name="B.4"></a> *B.4* Color adjustment

With **Brightness**, **Contrast**, **Saturation**, **Hue** and **Gamma** you match the result to your video. The middle button **neutral** resets each value.


## <a name="B.5"></a> *B.5* Suspending the effect

Hold down the **Suspend Effect** button above the preview to see the video without the effect. This lets you compare before and after quickly.


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Preview

![](./m/ui-c.png "Preview")

The preview shows the result at the current point in time. Above it you see the time position and the name of the chosen preset.

+ [*C.1* Display size](#C.1)
+ [*C.2* Display quality](#C.2)
+ [*C.3* Rendered preview](#C.3)


## <a name="C.1"></a> *C.1* Display size

The percentage field in the toolbar (e.g. **50%**) sets how large the image is shown. You can also change the size with <kbd>+</kbd> and <kbd>-</kbd>.


## <a name="C.2"></a> *C.2* Display quality

In the **Display** menu, choose between **slow - fast**, **Medium**, **Good** and **high quality - final result**. Lower quality makes the preview smoother; it has no effect on the result in the editing program.


## <a name="C.3"></a> *C.3* Rendered preview

If an effect is too complex to play smoothly, render a preview animation with **Preview** in the navigation. It then plays at full speed.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Timeline and keyframes

![](./m/ui-d.png "Playback and timeline")

+ [*D.1* Playback](#D.1)
+ [*D.2* Timeline](#D.2)
+ [*D.3* Keyframes](#D.3)


## <a name="D.1"></a> *D.1* Playback

The middle button starts and stops playback; the two outer buttons jump to the start or end. The line below shows the current position, the frame rate reached and the range played, e.g. "Play: 1.43 (46 fps) from 0.0 to 2.0".


## <a name="D.2"></a> *D.2* Timeline

The timeline stands for the length of the effect. The red vertical line is the time cursor; drag it to choose a point in time. The two markers at the ends limit the range that is played.

> :exclamation: In the editing program, the clip or the transition determines the length. It cannot be changed in Vitascene.


## <a name="D.3"></a> *D.3* Keyframes

Keyframes change an effect over time.

- **Switch on:** check **Keyframes** below the timeline.
- **Set:** put the time cursor at the desired point in time, then change a slider. The keyframe appears as a diamond in the timeline.
- **Change:** put the time cursor on the keyframe and move the slider.
- **Delete:** put the time cursor on the keyframe and press <kbd>Del</kbd>.

Between two keyframes, Vitascene calculates the values itself, so the effect changes evenly. If **Keyframes** is switched off, every change applies to the whole length.

Workshop [*W.2*](#workshop-keyframes) shows an example step by step.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Project and settings

![](./m/ui-e.png "Menu bar and toolbar")

+ [*E.1* Project](#E.1)
+ [*E.2* Export](#E.2)
+ [*E.3* Settings](#E.3)
+ [*E.4* Undo and redo](#E.4)


## <a name="E.1"></a> *E.1* Project

In the editing program, Vitascene stores its settings in the clip. You only need a separate project if you want to keep or pass on an effect. The commands are in the **File** menu and in the toolbar:

| Command | Effect |
|---|---|
| **New project** | Start with an empty effect |
| **Open ...** | Load a saved Vitascene project |
| **Save** / **Save as ...** | Save the project |
| **Append project ...** | Add another project at the end |
| **back to the editing program** | Save and return to the editing program (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* Export

Under **Export** you output the effect as an **Animation** (video file) or as **Single frames** (image sequence). This is useful for using an effect outside the editing program, e.g. as a background. In normal plugin use, the editing program renders, so no export is needed.


## <a name="E.3"></a> *E.3* Settings

### <a name="E.3.1"></a> *E.3.1* Search paths for images and animations

Projects do not contain the images and animations they use, only their paths. If you open a project on another computer, Vitascene looks for missing files in the folders listed here. Click **New** to add a folder and **Remove** to delete it. Subfolders are not searched.


## <a name="E.4"></a> *E.4* Undo and redo

<kbd>Ctrl</kbd>+<kbd>Z</kbd> undoes the last step; **Redo** in the **Edit** menu brings it back.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Vitascene in the editing program

Vitascene works the same way in all editing programs:

1. Put the Vitascene **filter** on a clip, or the Vitascene **transition** between two clips.
2. Open Vitascene from the effect controls.
3. Choose a preset and adjust it.
4. Return with <kbd>F12</kbd>. The settings remain stored in the clip.

The following sections show where to find the entries.

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Presets in the Effects panel](#F.1.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X and Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* Graphics card](#F.8)

> :bulb: Which versions of the editing programs are supported is shown in the overview [Plug-ins by video editing software](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

The workflow is the same in all editing programs. Only the names of the windows and menus differ; they are listed in the table for each program.

**As a filter**

![](./m/f-filter.png "Vitascene as a filter")

1. In the editing program's effects window, open the group (**Location** in the table).
2. Drag **Vitascene** onto the clip (**Insert**).
3. Open the Vitascene window in the effect controls (**Open**).

**As a transition**

![](./m/f-transition.png "Vitascene as a transition")

1. In the effects window, open the transitions group.
2. Drag **Vitascene** between two clips.
3. Open the Vitascene window in the transition's settings.

> :exclamation: In DaVinci Resolve, in step 2 choose the **Vitascene v6** effect under **Open FX** › **proDAD** (see [*F.4*](#F.4)). In Wondershare Filmora, step 3 does not apply; there every preset is a separate effect (see [*F.6*](#F.6)).

<!-- TODO: Check the display names of the entries in each host with 6.0. -->


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

Product information: [proDAD for Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Presets in the Effects panel

In Premiere Pro you find all Vitascene presets directly in the **Effects** panel under **Presets** › **Vitascene**, each with a preview image. You see at once what a preset looks like and apply it to the clip in one drag. You do not need the Vitascene window for this.

**Filter presets**

![](./m/f-premiere-presets-filter.png "Filter presets in Premiere Pro")

1. In the **Effects** panel, open the **Presets** › **Vitascene** folder.
2. Under **Filters**, open a group, e.g. **Film Look**.
3. Drag the preset onto the clip.

<div style="page-break-after: always;"></div>

**Transition presets**

![](./m/f-premiere-presets-transition.png "Transition presets in Premiere Pro")

1. In the **Effects** panel, open the **Presets** › **Vitascene** folder.
2. Under **Transitions**, open a group, e.g. **Glow Wipes**.
3. Drag the preset onto the cut between two clips.

The folders correspond to the groups in the Vitascene window. A filter preset adds the **Vitascene** effect, a transition preset adds the **Vitascene Transition** transition. For a transition you can also change group and preset directly in the **Effect Controls**. If you then open the Vitascene window (see [*F.1.2*](#F.1.2)), the chosen preset is already selected there and you can adjust it.

> :bulb: You can also find a preset by name with the search field at the top of the **Effects** panel, e.g. "Glow Wipe".

### <a name="F.1.2"></a> *F.1.2* Inserting and opening the Vitascene effect

| | Filter | Transition |
|---|---|---|
| Location | **Effects** › **Video Effects** › **proDAD** | **Effects** › **Video Transitions** › **proDAD** |
| Insert | Drag onto the clip | Drag between two clips |
| Open | **Effect Controls** › Vitascene › **Setup** | Click the transition › **Effect Controls** › **Custom** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

Product information: [proDAD for EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | Filter | Transition |
|---|---|---|
| Location | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| Insert | Drag onto the clip | Drag between two clips |
| Open | Double-click the entry in the **Information palette** | Double-click the entry in the **Information palette** |


Every change in Vitascene also appears immediately in the EDIUS preview.


## <a name="F.3"></a> *F.3* MAGIX Video Pro X and Video deluxe

Product information: [proDAD for MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | Filter | Transition |
|---|---|---|
| Location | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| Insert | Select the clip, then click **Vitascene** | Drag into the transition of two overlapping clips |
| Open | Starts directly | Right-click the transition › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

Product information: [proDAD for DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

In Resolve the Vitascene effect is called **Vitascene v6**. It is a placeholder: its **Edit...** button opens the Vitascene window, where you choose and adjust the preset.

| | Filter | Transition |
|---|---|---|
| Location | **Edit** page › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | **Edit** page › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| Insert | Drag onto the clip | Drag onto the cut between two clips (trim the clips first so there is material for the transition) |
| Open | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | Click the transition › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

Until you choose a preset, Resolve shows a checkerboard pattern. To return to Resolve, press <kbd>F12</kbd> or close the Vitascene window and answer the question with **Yes**.

<!-- TODO: Vitascene v6 is only active with a full license (Holger: leave as is). Note for users needed? -->

> :bulb: **Vitascene OFX is a separate product.** If you have also installed it, you see 51 more groups in **Open FX** whose names start with "Vitascene", such as **Vitascene Film Look FX / Film Look**. In them every preset is a ready-made effect with the suffix "-- Vitascene", without the Vitascene window and without **Edit...**. These effects are not part of Vitascene Full or LE (see [Vitascene and Vitascene OFX](#vitascene-ofx)).
>
> You always find the adjustable Vitascene under **Open FX** › **proDAD** › **Vitascene v6**. Product pages: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html), [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html), [proDAD for DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

Product information: [proDAD for VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | Filter | Transition |
|---|---|---|
| Location | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| Insert | Drag onto the clip | Drag between two overlapping clips |
| Choose preset | In the **Video Event FX** window, from the list of presets | In the transition window, from the list of presets |


There is one entry per group, e.g. **Vitascene Film Look**. You choose the individual presets of the group as a preset in VEGAS.

<!-- TODO: Check the workflow in VEGAS 23 with 6.0 (preset list, opening the Vitascene window). -->


## <a name="F.6"></a> *F.6* Wondershare Filmora

Every preset appears as its own effect, sorted by effect package and group. Here too you apply the presets as they are; the Vitascene window does not open.

| | Filter | Transition |
|---|---|---|
| Location | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| Insert | Drag onto the clip | Drag between two clips |


> :exclamation: For fast rendering on the graphics card, **Use GPU** must be switched on in Filmora.

<!-- TODO: Check menu paths in Filmora; so far only checked in the test host. -->


## <a name="F.7"></a> *F.7* Pinnacle Studio

Product information: [proDAD for Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | Filter | Transition |
|---|---|---|
| Location | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| Insert | Drag onto the clip | Drag to the end of a clip |
| Open | Double-click the magenta line in the clip › **Edit** | Right-click the transition › **Transition effects** › **Edit** › **Edit** |


After returning from Vitascene, confirm Studio's dialog with **OK**.


## <a name="F.8"></a> *F.8* Graphics card

Vitascene always renders on the graphics card. Whether the images are also exchanged with the editing program directly on the graphics card depends on the program and its settings:

| Editing program | Fast path |
|---|---|
| Adobe Premiere Pro | Renderer **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | GPU processing **CUDA** or **OpenCL** |
| MAGIX | automatic |
| Wondershare Filmora | Switch on **Use GPU** |
| VEGAS Pro, EDIUS, Pinnacle Studio | Exchange via main memory |

<!-- TODO: Direct paths only checked on NVIDIA so far; add a note for AMD/Intel when known. -->


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Help, info, updates

The **Help** menu contains:

| Command | Effect |
|---|---|
| **Manual ...** | Open this manual (<kbd>F1</kbd>) |
| **About Vitascene ...** | Show version and license |
| **Activate...** / **Import licence file ...** | Unlock Vitascene |
| **Service update ...** | Look for a newer version |
| **In case of problems, please send us an E-mail...** | Prepare a support request |
| **Open Vitascene homepage...** | Tips, FAQ and news |

On the web:

- Frequently asked questions: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Manuals and tutorials: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Contact support: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* Keyboard shortcuts

| Keys | Effect | See also |
|:---|:---|:---|
| <kbd>F12</kbd> | Save and return to the editing program | [*F*](#F) |
| <kbd>F1</kbd> | Open the manual | [*G*](#G) |
| <kbd>Space</kbd> | Start and stop playback | [*D.1*](#D.1) |
| <kbd>Del</kbd> | Delete the keyframe at the time cursor | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | Enlarge / reduce the preview | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Undo | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | Save the project | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | Open a project | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | Quit | |

<!-- TODO: Check shortcuts with 6.0 (Space, Ctrl+O). -->


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* Effect packages

Vitascene 6 contains 1,972 presets: 294 filters and 1,678 transitions in 20 effect packages.

### Filters

| Package | Presets | Contents |
|---|---:|---|
| Film Look FX | 63 | Cinema looks, extreme looks and old film |
| Art Look FX | 43 | Tinted film looks, art and contrast looks |
| Defocus/Blur FX | 15 | Blur and bokeh |
| Photo Frame FX | 36 | Photo frames, masks and picture-in-picture |
| Lights/Reflections FX | 44 | Light rays, sparkles, starbursts, spotlight |
| Text/Logo FX | 74 | Rays, light, shadow, aura and bevel for text and logos |
| View FX | 19 | Glass, dirt and tilt-shift |

### Transitions

| Package | Presets | Contents |
|---|---:|---|
| Text | 48 | Transitions with a text effect |
| Only IN/OUT | 172 | Effects only for fading in or out |
| Defocus and Blur | 25 | Soft transitions with blur and bokeh |
| Glitch | 316 | Digital distortions |
| Seamless | 671 | Seamless transitions with motion |
| Spectral | 153 | Color spectra and refraction |
| Ripples | 43 | Waves and circles |
| Lights and Reflections | 68 | Glitter, sparkles, light and light rays |
| Glow | 37 | Glowing wipes |
| Fire and Ice | 33 | Burn-through, frost, rainbow |
| Misc | 31 | Shapes, radial and miscellaneous |
| Classics | 24 | Classic wipes |
| Stripe | 57 | Stripes, bricks, echo, fan, leaves, trails |

<!-- TODO: Check whether the effect packages are sold separately and have the same names in all hosts. -->
