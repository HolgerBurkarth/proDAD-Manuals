<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (fr). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/fr.json).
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

![](./m/splash.png "Écran de démarrage de proDAD Vitascene 6")

Vitascene est un logiciel d'effets de lumière et d'effets vidéo. Il fonctionne comme programme autonome et comme plugin dans de nombreux logiciels de montage, par exemple Adobe Premiere Pro, DaVinci Resolve, EDIUS, MAGIX et VEGAS Pro. Vous appliquez Vitascene comme **filtre** sur un clip ou comme **transition** entre deux clips.

Près de 2 000 presets prêts à l'emploi sont disponibles : looks cinéma, flou et bokeh, rayons de lumière et reflets, effets pour textes et graphiques avec canal alpha, et des centaines de transitions, des volets, zooms et déformations jusqu'à plus de 300 effets glitch. La luminosité, le contraste et la couleur sont réglables et peuvent évoluer dans le temps avec des images clés. Vitascene calcule sur la carte graphique et affiche l'aperçu en temps réel, même en haute résolution jusqu'à 8K.

Le principe est simple : choisir un preset, l'ajuster si nécessaire, c'est fini.

Page produit : [https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Remplacer le lien par la page produit de Vitascene 6 dès qu'elle existe. Introduction d'après la page V5 PRO (état au 18/12/2026). -->

---

**Développeur du logiciel :** Holger Burkarth<br>
**Auteur du manuel :** Holger Burkarth. Cette documentation a été rédigée avec l'aide de l'IA.<br>
**Holger Burkarth en ligne :** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: Ajouter le lien LinkedIn de Holger. -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> Sommaire

+ [*p.2* À propos de proDAD](#prodad)
+ [*p.3* Contact et mentions légales](#contact)
+ [*p.4* Nouveautés de Vitascene 6](#new-features)
+ [*p.5* Configuration requise](#system-requirements)
+ [*p.6* Installation](#installation)
+ [*p.7* Activation et licences](#activation)
+ [*p.8* Interface principale](#MainUI)
+ [*W* Ateliers](#workshops)
+ [*A* Navigation](#A)
+ [*B* Ajuster l'effet](#B)
+ [*C* Aperçu](#C)
+ [*D* Timeline et images clés](#D)
+ [*E* Projet et réglages](#E)
+ [*F* Vitascene dans le logiciel de montage](#F)
+ [*G* Aide, infos, mises à jour](#G)
+ [*X.1* Raccourcis clavier](#short-cuts)
+ [*X.2* Packs d'effets](#effect-packs)


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> À propos de proDAD

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD est une entreprise allemande spécialisée dans le développement et la distribution de logiciels de montage vidéo et de retouche d'image de haute qualité. Depuis sa création en 1990, proDAD s'est imposée comme fournisseur de solutions innovantes pour le montage vidéo.

proDAD associe son expérience des technologies numériques de l'image et de la vidéo à son propre développement logiciel. Ses produits offrent des outils pour optimiser, éditer et mettre en forme vidéos et images : effets, filtres, stabilisation et plus encore. Ils se distinguent par une utilisation simple, de hautes performances et une excellente qualité, et conviennent aussi bien aux débutants qu'aux professionnels.

La stabilisation vidéo est l'un des points forts de proDAD. L'entreprise a développé plusieurs procédés brevetés qui réduisent efficacement les tremblements et donnent une image stable et professionnelle. De nombreux professionnels du cinéma, de la télévision et du sport utilisent cette technologie.

proDAD collabore étroitement avec les principaux éditeurs de logiciels de montage. Les produits existent en programmes autonomes, mais s'intègrent aussi parfaitement comme plugins dans les logiciels de montage existants. Monteurs, cinéastes, YouTubeurs et autres créatifs du monde entier les utilisent pour réaliser des vidéos impressionnantes.


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> Contact et mentions légales

### Coordonnées

Chez proDAD, nous répondons volontiers à toutes vos questions sur notre programme.

- **E-mail :** [support@prodad.com](mailto:support@prodad.com)
- **Téléphone :** +49 (0)7462 9459 0
- **Adresse postale :** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Allemagne
- **Site web :** [www.proDAD.com](https://www.prodad.com)
- **Formulaire de contact :** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> Licence et copyright

**Vitascene** est un logiciel propriétaire développé et distribué par proDAD GmbH. Copyright © 2027 proDAD GmbH. Tous droits réservés. L'utilisation du logiciel est soumise aux conditions de licence de proDAD GmbH. Tous les produits et marques cités sont des marques de leurs propriétaires respectifs.

### Contrat de licence

- **Installation :** en installant le logiciel, vous acceptez les conditions de copyright, le contrat de licence et la procédure de licence.
- **Utilisation :** proDAD GmbH vous accorde le droit d'utiliser ce produit conformément à sa destination sur un ordinateur.
- **Responsabilité :** l'étendue de la responsabilité pour toute réclamation est limitée au remplacement ou au prix d'achat du produit. proDAD GmbH et ses concédants ne sont pas responsables des dommages résultant de l'impossibilité d'utiliser ce produit.
- **Documentation :** ce manuel a été rédigé avec le plus grand soin ; proDAD décline toutefois toute responsabilité quant aux conséquences d'indications ou d'informations inexactes. Sous réserve de modifications techniques et visuelles.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Allemagne * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Nouveautés de Vitascene 6

Par rapport à Vitascene 5, la plupart des changements se trouvent sous le capot :

- **Plus rapide grâce à la carte graphique :** Vitascene calcule désormais avec Direct3D 11. Lorsque le logiciel de montage le permet, Vitascene échange les images directement sur la carte graphique (par ex. CUDA dans Adobe Premiere Pro, OpenCL ou CUDA dans DaVinci Resolve). L'aperçu et l'export sont nettement plus rapides.
- **Profondeur de couleur plus élevée :** dans Premiere Pro, DaVinci Resolve et VEGAS Pro, Vitascene traite aussi les images en virgule flottante 32 bits.
- **Nouveaux logiciels de montage :** Vitascene fonctionne aussi dans Wondershare Filmora et dans les versions actuelles des logiciels de montage connus (voir [*F* Vitascene dans le logiciel de montage](#F)).
- **Presets directement dans Premiere Pro :** les 1 972 presets sont disponibles dans le panneau Effets de Premiere Pro sous **Préconfigurations** › **Vitascene**, chacun avec une image d'aperçu (voir [*F.1.1*](#F.1.1)).
- **Interface revue :** un design sombre et plus calme, de nouvelles icônes et une recherche dans les presets.

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.5* <a name="system-requirements"></a> Configuration requise

- Windows 10 ou 11, 64 bits
- Carte graphique compatible Direct3D 11
- Un des logiciels de montage pris en charge (voir [*F*](#F))

Informations à jour sur la page produit : [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

## *p.6* <a name="installation"></a> Installation

Le programme d'installation installe Vitascene et configure les plugins pour tous les logiciels de montage trouvés. Redémarrez ensuite le logiciel de montage pour qu'il trouve les effets Vitascene.

- Version de démonstration : [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Mise à niveau depuis une version antérieure : [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> Activation et licences

### <a name="activation-steps"></a> Activer Vitascene

Après l'achat, vous recevez un code d'activation (numéro de série), par e-mail en cas de livraison électronique. Pour activer Vitascene :

> 1. Lancez Vitascene, comme programme autonome ou comme plugin depuis le logiciel de montage.

> 2. Dans le menu **Aide**, choisissez **Activer...**.

![Menu Aide avec la commande Activer](./m/activate-menu.png)

> 3. Saisissez le code d'activation et cliquez sur **Activer**.

> :exclamation: L'activation nécessite une connexion Internet. En cas d'échec, vérifiez le code et les paramètres de sécurité (par ex. pare-feu), puis réessayez.

Un code d'activation vaut pour le programme autonome et pour tous les plugins. Il est actif sur un ordinateur. Pour passer Vitascene sur un autre ordinateur, réinitialisez l'activation dans votre compte client (voir ci-dessous), puis activez Vitascene sur le nouvel ordinateur avec le même code.

### <a name="account"></a> Compte client sur prodad.com

Créez un compte client sur [www.prodad.com](https://www.prodad.com) avec la même adresse e-mail que lors de l'achat. Confirmez le compte via le lien de l'e-mail de confirmation. Vous trouverez ensuite en haut à droite, sous **Mon compte** › **Mes achats** :

- tous les produits achetés avec leurs codes d'activation,
- à côté de chaque code, le bouton **Réinitialiser l'activation**. Le code redevient alors libre, par exemple pour un ordinateur neuf ou réinstallé.

- Créer et confirmer un compte : [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- Réinitialiser soi-même l'activation : [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- Code perdu : [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

Si le support vous a envoyé un fichier de licence, chargez-le via **Aide** › **Chargement du fichier de licence ...**.

<!-- TODO: Vérifier la boîte de dialogue d'activation de la 6.0. -->

### <a name="demo-mode"></a> Reconnaître la version de démonstration

Sans activation, Vitascene fonctionne en version de démonstration. Tous les effets peuvent être essayés, mais le résultat dans le logiciel de montage porte un filigrane. Vous reconnaissez la version de démonstration à :

- **Barre de titre :** **[non enregistré]** suit le nom du programme.
- **Fenêtre d'information :** sous **Aide** › **À propos de Vitascene ...**, on lit **Ce programme n'est pas encore enregistré !** au lieu de votre nom de licencié.
- **Filigrane** dans l'aperçu et dans la vidéo exportée.

Après l'activation, ces indications disparaissent.

### <a name="licenses"></a> Licences : Full et LE

| | Full | LE |
|---|---|---|
| Presets | les 1 972 (294 filtres, 1 678 transitions) | une sélection (Vitascene 5 : plus de 320) |
| Programme autonome et plugins | oui | oui |
| DaVinci Resolve : Vitascene avec sa propre fenêtre, presets réglables | oui | non |

Les prix et le contenu exact figurent sur la [page produit](https://www.prodad.com/VitaScene-V5-PRO-103685.html). Vos licences et codes achetés se trouvent dans votre [compte client](#account).

### <a name="vitascene-ofx"></a> Vitascene et Vitascene OFX

En plus de Vitascene (Full et LE), il existe un produit distinct, **Vitascene OFX**, pour DaVinci Resolve et VEGAS Pro. Il s'achète et s'installe séparément.

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| Ce que vous obtenez | un effet qui ouvre la fenêtre Vitascene ; vous y choisissez et ajustez le preset | chaque preset comme effet prêt à l'emploi dans le logiciel de montage (51 groupes dans Resolve) |
| Réglages | preset librement réglable, avec images clés | seulement les réglages du logiciel de montage, pas de fenêtre Vitascene |
| Programme autonome | oui | non |
| Logiciels de montage | tous ceux du chapitre [*F*](#F) | DaVinci Resolve, VEGAS Pro |
| Page produit | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

Ce manuel décrit Vitascene. Les effets prêts à l'emploi de Vitascene OFX (aussi appelés « Instant-FX ») n'en font pas partie.


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> Interface principale

Vitascene s'ouvre depuis le logiciel de montage dans sa propre fenêtre. La version autonome a la même interface.

![Fenêtre principale](./m/mainui.png "Fenêtre principale de Vitascene 6 avec les zones A à G")

+ [*A* Navigation](#A) : choisir les zones et les pages de Vitascene
+ [*B* Ajuster l'effet](#B) : choisir les presets et régler les curseurs
+ [*C* Aperçu](#C) : voir le résultat
+ [*D* Timeline et images clés](#D) : lire, choisir un instant, modifications dans le temps
+ [*E* Projet et réglages](#E) : barre de menus et barre d'outils
+ [*F* Vitascene dans le logiciel de montage](#F) : insérer l'effet et revenir
+ [*G* Aide, infos, mises à jour](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Ateliers

+ [*W.1* Démarrage rapide](#workshop-quick-start)
+ [*W.2* Animer un filtre avec des images clés](#workshop-keyframes)
+ [*W.3* Ajuster une transition](#workshop-transition)
+ [*W.4* Enregistrer son propre preset](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* Démarrage rapide

Voici comment appliquer un filtre Vitascene à un clip. L'exemple est Adobe Premiere Pro ; dans les autres logiciels de montage, les entrées se trouvent à l'endroit indiqué au chapitre [*F*](#F).

> :exclamation: Les ateliers utilisent la fenêtre Vitascene. Dans DaVinci Resolve, utilisez pour cela l'effet **Vitascene v6** (voir [*F.4*](#F.4)). Dans Wondershare Filmora, vous choisissez les presets directement dans le logiciel de montage et ne les ajustez pas davantage (voir [*F.6*](#F.6)).

> :bulb: Dans Premiere Pro, c'est encore plus rapide : faites glisser un preset directement depuis **Préconfigurations** › **Vitascene** sur le clip (voir [*F.1.1*](#F.1.1)).

> 1. Faites glisser l'effet **Vitascene** depuis les effets vidéo (dossier **proDAD**) sur un clip de la timeline.

> 2. Ouvrez Vitascene avec le bouton dans les options d'effet du clip.

> 3. En haut de la liste des presets, choisissez un groupe, par ex. **Film Look**. Un clic sur une vignette affiche aussitôt l'effet dans l'[*C* Aperçu](#C).

![](./m/workshop-quickstart-2.png "Choisir un preset")

> :bulb: Le champ de recherche au-dessus des presets trouve les effets par leur nom, par ex. « Heart ».

> 4. Ajustez l'effet si nécessaire, par ex. la luminosité ou l'intensité (voir [*B* Ajuster l'effet](#B)).

> 5. Revenez avec <kbd>F12</kbd> ou avec le bouton **Retour au programme d'édition**. Vitascene enregistre automatiquement les réglages dans le clip.

![](./m/workshop-quickstart-3.png "Retour au logiciel de montage")

Pour modifier l'effet plus tard, rouvrez Vitascene depuis les options d'effet du clip.


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* Animer un filtre avec des images clés

Un effet ne doit pas forcément rester identique sur toute sa durée. Avec les images clés, vous pouvez par ex. le faire apparaître lentement. Exemple : des rayons de lumière (**Rays**) qui s'intensifient derrière un titre.

> 1. Appliquez Vitascene au clip et choisissez un preset du groupe **Text/Logo + Rays** (voir [*W.1*](#workshop-quick-start)).

> 2. Activez **Images clés** sous la timeline.

![](./m/workshop-keyframes-1.png "Activer les images clés")

> 3. Placez le curseur temporel au début. Faites glisser le curseur de l'intensité des rayons sur une petite valeur. Vitascene crée automatiquement une image clé à cet endroit.

> 4. Placez le curseur temporel à peu près au milieu et faites glisser le même curseur sur une valeur élevée. Une deuxième image clé est créée.

![](./m/workshop-keyframes-2.png "Deux images clés dans la timeline")

> 5. Lisez l'effet (<kbd>Espace</kbd> ou bouton de lecture). Les rayons s'intensifient régulièrement entre les deux images clés.

> 6. Revenez au logiciel de montage avec <kbd>F12</kbd>.

> :bulb: Pour supprimer une image clé, placez le curseur temporel dessus et appuyez sur <kbd>Suppr</kbd>. Plus d'informations en [*D.3*](#D.3).


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* Ajuster une transition

> 1. Faites glisser **Vitascene** depuis les transitions du logiciel de montage entre deux clips (voir [*F*](#F)).

> 2. Ouvrez Vitascene depuis les réglages de la transition.

> 3. Choisissez un groupe dans **Transition Group**, par ex. **Shape Wipes**, et cliquez sur un preset.

![](./m/workshop-transition-1.png "Choisir un preset de transition")

> 4. Lisez la transition dans l'aperçu. Dans la timeline, vous voyez comment le clip A passe au clip B.

> 5. Modifiez par ex. la couleur de la lumière ou la douceur du bord avec les curseurs (voir [*B*](#B)).

> 6. Revenez au logiciel de montage avec <kbd>F12</kbd>.

> :exclamation: C'est le logiciel de montage qui détermine la durée de la transition. Modifiez-la là-bas, pas dans Vitascene.


## <a name="workshop-own-preset"></a> *W.4* Enregistrer son propre preset

Lorsque vous avez réglé un effet à votre goût, enregistrez-le comme preset personnel et réutilisez-le dans d'autres clips.

> 1. Terminez le réglage de l'effet.

> 2. Enregistrez-le dans la liste des presets comme nouveau preset et donnez-lui un nom.

> 3. Dans un autre clip, vous trouvez le preset dans la même liste et l'appliquez d'un clic.

<!-- TODO: Genauen Weg zum Speichern einer eigenen Vorlage prüfen. -->


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Navigation

![](./m/ui-a.png "Navigation")

À gauche de la fenêtre, vous choisissez sur quoi vous travaillez. La navigation affiche Vitascene au choix comme :

- **Navigation :** les pages dans l'ordre de travail habituel.
- **Arborescence :** tous les éléments de l'effet actuel sous forme d'arborescence.

Le basculement se fait en bas de la navigation.

+ [*A.1* Zones](#A.1)
+ [*A.2* Précédent et suivant](#A.2)


## <a name="A.1"></a> *A.1* Zones

| Zone | Rôle |
|---|---|
| **Modèles de filtres** | Choisir les presets (dans une transition, les presets de transition) |
| **Vidéo A** / **Vidéo B** | Source de l'effet ; dans le logiciel de montage, la vidéo du clip |
| **Filtres** | Les curseurs de l'effet proprement dit, voir [*B*](#B) |
| **Correction des couleurs** | Luminosité, contraste, saturation, teinte, gamma |
| **Prévisualisation** | Créer un aperçu calculé, voir [*C.3*](#C.3) |
| **Export** | Sortir une animation ou des images fixes, voir [*E.2*](#E.2) |
| **Paramètres** | Voir [*E.3*](#E.3) |
| **Projets récents** | Ouvrir un projet antérieur |


## <a name="A.2"></a> *A.2* Précédent et suivant

Comme dans un navigateur web, **Précédent** et **Suivant** permettent de passer d'une page récemment visitée à l'autre. Les deux commandes se trouvent dans le menu **Extras**.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Ajuster l'effet

![](./m/ui-b.png "Presets et curseurs")

En haut se trouvent les presets, en dessous les curseurs de l'effet choisi. Chaque preset est un effet complet ; les curseurs le modifient.

+ [*B.1* Choisir un preset](#B.1)
+ [*B.2* Utiliser les curseurs](#B.2)
+ [*B.3* Source : Vidéo A et Vidéo B](#B.3)
+ [*B.4* Correction des couleurs](#B.4)
+ [*B.5* Suspendre l'effet](#B.5)


## <a name="B.1"></a> *B.1* Choisir un preset

- La liste en haut permet de choisir un groupe, par ex. **Film Look** ou **Sparkle**. La flèche à côté mène au groupe parent.
- Un clic sur une vignette applique le preset. Le preset choisi est entouré de couleur.
- Le champ de recherche trouve les presets par leur nom.
- Le bouton en haut à droite permet de choisir l'affichage de la liste (grandes ou petites icônes, liste).

> :bulb: Sous les presets se trouve un curseur **Spécialisation**. Il rassemble les curseurs les plus importants du preset choisi, sans changer de page.

<!-- TODO: Regler "Spezialisierung" in 6.0 prüfen. -->


## <a name="B.2"></a> *B.2* Utiliser les curseurs

![](./m/slider.png "Curseur avec champs pour minimum, valeur par défaut et maximum")

À côté du curseur, chaque réglage possède trois boutons et un champ numérique :

- **Faire glisser le curseur :** modifier la valeur grossièrement.
- **Bouton gauche et droit :** passe à la plus petite ou à la plus grande valeur usuelle.
- **Bouton du milieu (par ex. « 0 % » ou « neutre ») :** remet le curseur à sa valeur par défaut.
- **Champ numérique :** saisir la valeur exacte ; les petites flèches à côté la modifient pas à pas.

Si **Images clés** est activé, chaque modification crée une image clé à l'instant actuel (voir [*D.3*](#D.3)).


## <a name="B.3"></a> *B.3* Source : Vidéo A et Vidéo B

Dans le logiciel de montage, **Vidéo A** est le clip sur lequel se trouve le filtre. Dans une transition, **Vidéo A** est le premier et **Vidéo B** le second clip. En général, rien n'est à régler ici.

Sous **Type de remplissage**, vous pouvez utiliser une couleur unie (**Unicolore**) ou une **Image / Animation** à la place de la vidéo, par ex. pour appliquer un effet à un logo.


## <a name="B.4"></a> *B.4* Correction des couleurs

Avec **Luminosité**, **Contraste**, **Saturation**, **Teinte** et **Gamma**, vous adaptez le résultat à votre vidéo. Le bouton du milieu **neutre** réinitialise chaque valeur.


## <a name="B.5"></a> *B.5* Suspendre l'effet

Maintenez le bouton **Arrêter l'effet** au-dessus de l'aperçu enfoncé pour voir la vidéo sans l'effet. Vous comparez ainsi rapidement avant et après.


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Aperçu

![](./m/ui-c.png "Aperçu")

L'aperçu montre le résultat à l'instant actuel. Au-dessus figurent la position temporelle et le nom du preset choisi.

+ [*C.1* Taille d'affichage](#C.1)
+ [*C.2* Qualité d'affichage](#C.2)
+ [*C.3* Aperçu calculé](#C.3)


## <a name="C.1"></a> *C.1* Taille d'affichage

Le champ de pourcentage dans la barre d'outils (par ex. **50%**) détermine la taille de l'image affichée. Vous pouvez aussi modifier la taille avec <kbd>+</kbd> et <kbd>-</kbd>.


## <a name="C.2"></a> *C.2* Qualité d'affichage

Dans le menu **Affichage**, choisissez entre **basse - rapide**, **Moyen**, **Bon** et **haute qualité - résultat final**. Une qualité plus faible rend l'aperçu plus fluide ; elle n'a aucune influence sur le résultat dans le logiciel de montage.


## <a name="C.3"></a> *C.3* Aperçu calculé

Si un effet est trop lourd pour être lu de façon fluide, calculez une animation d'aperçu via **Prévisualisation** dans la navigation. Elle est ensuite lue à pleine vitesse.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Timeline et images clés

![](./m/ui-d.png "Lecture et timeline")

+ [*D.1* Lecture](#D.1)
+ [*D.2* Timeline](#D.2)
+ [*D.3* Images clés](#D.3)


## <a name="D.1"></a> *D.1* Lecture

Le bouton du milieu démarre et arrête la lecture ; les deux boutons extérieurs sautent au début ou à la fin. La ligne en dessous indique la position actuelle, la cadence atteinte et la plage lue, par ex. « Play: 1,43 (46 fps) de 0,0 à 2,0 ».


## <a name="D.2"></a> *D.2* Timeline

La timeline représente la durée de l'effet. Le trait vertical rouge est le curseur temporel ; faites-le glisser pour choisir un instant. Les deux repères aux extrémités délimitent la plage lue.

> :exclamation: Dans le logiciel de montage, c'est le clip ou la transition qui détermine la durée. Elle ne peut pas être modifiée dans Vitascene.


## <a name="D.3"></a> *D.3* Images clés

Les images clés modifient un effet dans le temps.

- **Activer :** cochez **Images clés** sous la timeline.
- **Créer :** placez le curseur temporel à l'instant voulu, puis modifiez un curseur. L'image clé apparaît sous forme de losange dans la timeline.
- **Modifier :** placez le curseur temporel sur l'image clé et déplacez le curseur.
- **Supprimer :** placez le curseur temporel sur l'image clé et appuyez sur <kbd>Suppr</kbd>.

Entre deux images clés, Vitascene calcule lui-même les valeurs ; l'effet change donc de façon régulière. Si **Images clés** est désactivé, chaque modification s'applique à toute la durée.

L'atelier [*W.2*](#workshop-keyframes) montre un exemple pas à pas.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Projet et réglages

![](./m/ui-e.png "Barre de menus et barre d'outils")

+ [*E.1* Projet](#E.1)
+ [*E.2* Exporter](#E.2)
+ [*E.3* Réglages](#E.3)
+ [*E.4* Annuler et rétablir](#E.4)


## <a name="E.1"></a> *E.1* Projet

Dans le logiciel de montage, Vitascene enregistre ses réglages dans le clip. Un projet séparé n'est utile que si vous voulez conserver ou transmettre un effet. Les commandes se trouvent dans le menu **Fichier** et dans la barre d'outils :

| Commande | Action |
|---|---|
| **Nouveau projet** | Commencer avec un effet vide |
| **Ouvrir ...** | Charger un projet Vitascene enregistré |
| **Enregistrer** / **Enregistrer sous ...** | Enregistrer le projet |
| **Ajouter projet ...** | Ajouter un autre projet à la fin |
| **Retour au programme d'édition** | Enregistrer et revenir au logiciel de montage (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* Exporter

Sous **Export**, vous sortez l'effet sous forme d'**Animation** (fichier vidéo) ou de **Images individuelles** (séquence d'images). C'est utile pour utiliser un effet en dehors du logiciel de montage, par ex. comme arrière-plan. En utilisation normale comme plugin, c'est le logiciel de montage qui calcule ; aucun export n'est alors nécessaire.


## <a name="E.3"></a> *E.3* Réglages

### <a name="E.3.1"></a> *E.3.1* Chemins de recherche pour images et animations

Les projets ne contiennent pas les images et animations utilisées, seulement leur chemin. Si vous ouvrez un projet sur un autre ordinateur, Vitascene cherche les fichiers manquants dans les dossiers indiqués ici. **Nouveau** ajoute un dossier, **Supprimer** le supprime.

> :exclamation: Les sous-dossiers ne sont pas parcourus.


## <a name="E.4"></a> *E.4* Annuler et rétablir

<kbd>Ctrl</kbd>+<kbd>Z</kbd> annule la dernière étape ; **Rétablir** dans le menu **Édition** la rétablit.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Vitascene dans le logiciel de montage

Vitascene fonctionne de la même façon dans tous les logiciels de montage :

1. Placer le **filtre** Vitascene sur un clip ou la **transition** Vitascene entre deux clips.
2. Ouvrir Vitascene depuis les options d'effet.
3. Choisir un preset et l'ajuster.
4. Revenir avec <kbd>F12</kbd>. Les réglages restent enregistrés dans le clip.

Les sections suivantes indiquent où trouver les entrées.

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Presets dans le panneau Effets](#F.1.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X et Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* Carte graphique](#F.8)

> :bulb: Les versions des logiciels de montage prises en charge figurent dans l'aperçu [Plugins par logiciel de montage](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

Le déroulement est le même partout. Seuls les noms des fenêtres et des menus diffèrent ; ils figurent dans le tableau de chaque logiciel.

**Comme filtre**

![](./m/f-filter.png "Vitascene comme filtre")

1. Dans la fenêtre des effets du logiciel de montage, ouvrir le groupe (**Emplacement** dans le tableau).
2. Faire glisser **Vitascene** sur le clip (**Insérer**).
3. Ouvrir la fenêtre Vitascene dans les options d'effet (**Ouvrir**).

**Comme transition**

![](./m/f-transition.png "Vitascene comme transition")

1. Dans la fenêtre des effets, ouvrir le groupe des transitions.
2. Faire glisser **Vitascene** entre deux clips.
3. Ouvrir la fenêtre Vitascene dans les réglages de la transition.

> :exclamation: Dans DaVinci Resolve, choisissez à l'étape 2 l'effet **Vitascene v6** sous **Open FX** › **proDAD** (voir [*F.4*](#F.4)). Dans Wondershare Filmora, l'étape 3 n'existe pas ; chaque preset y est un effet distinct (voir [*F.6*](#F.6)).

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

Infos produit : [proDAD pour Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Presets dans le panneau Effets

Dans Premiere Pro, vous trouvez tous les presets Vitascene directement dans le panneau **Effets** sous **Préconfigurations** › **Vitascene**, chacun avec une image d'aperçu. Vous voyez tout de suite l'effet d'un preset et l'appliquez au clip d'un simple glisser. La fenêtre Vitascene n'est pas nécessaire pour cela.

**Presets de filtre**

![](./m/f-premiere-presets-filter.png "Presets de filtre dans Premiere Pro")

1. Dans le panneau **Effets**, ouvrez le dossier **Préconfigurations** › **Vitascene**.
2. Sous **Filtres**, ouvrez un groupe, par ex. **Rendu cinématographique**.
3. Faites glisser le preset sur le clip.

<div style="page-break-after: always;"></div>

**Presets de transition**

![](./m/f-premiere-presets-transition.png "Presets de transition dans Premiere Pro")

1. Dans le panneau **Effets**, ouvrez le dossier **Préconfigurations** › **Vitascene**.
2. Sous **Transitions**, ouvrez un groupe, par ex. **Glow Wipes**.
3. Faites glisser le preset sur la coupe entre deux clips.

Les dossiers correspondent aux groupes de la fenêtre Vitascene. Un preset de filtre ajoute l'effet **Vitascene**, un preset de transition ajoute la transition **Vitascene Transition**. Pour une transition, vous pouvez aussi changer de groupe et de preset directement dans les **Options d'effet**. Si vous ouvrez ensuite la fenêtre Vitascene (voir [*F.1.2*](#F.1.2)), le preset choisi y est déjà sélectionné et vous pouvez l'ajuster.

> :bulb: Le champ de recherche en haut du panneau **Effets** trouve aussi un preset par son nom, par ex. « Glow Wipe ».

### <a name="F.1.2"></a> *F.1.2* Insérer et ouvrir l'effet Vitascene

| | Filtre | Transition |
|---|---|---|
| Emplacement | **Effets** › **Effets vidéo** › **proDAD** | **Effets** › **Transitions vidéo** › **proDAD** |
| Insérer | Faire glisser sur le clip | Faire glisser entre deux clips |
| Ouvrir | **Options d'effet** › Vitascene › **Configurer** | Cliquer sur la transition › **Options d'effet** › **Personnalisé** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

Infos produit : [proDAD pour EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | Filtre | Transition |
|---|---|---|
| Emplacement | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| Insérer | Faire glisser sur le clip | Faire glisser entre deux clips |
| Ouvrir | Double-clic sur l'entrée dans la **Information palette** | Double-clic sur l'entrée dans la **Information palette** |


Chaque modification dans Vitascene apparaît aussitôt dans l'aperçu d'EDIUS.


## <a name="F.3"></a> *F.3* MAGIX Video Pro X et Video deluxe

Infos produit : [proDAD pour MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | Filtre | Transition |
|---|---|---|
| Emplacement | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| Insérer | Sélectionner le clip, puis cliquer sur **Vitascene** | Faire glisser dans la transition de deux clips qui se chevauchent |
| Ouvrir | Démarre directement | Clic droit sur la transition › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

Infos produit : [proDAD pour DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

Dans Resolve, l'effet de Vitascene s'appelle **Vitascene v6**. C'est un conteneur : son bouton **Edit...** ouvre la fenêtre Vitascene, dans laquelle vous choisissez et ajustez le preset.

| | Filtre | Transition |
|---|---|---|
| Emplacement | Page **Edit** › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | Page **Edit** › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| Insérer | Faire glisser sur le clip | Faire glisser sur la coupe entre deux clips (raccourcir les clips avant pour qu'il y ait de la matière pour la transition) |
| Ouvrir | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | Cliquer sur la transition › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

Tant que vous n'avez pas choisi de preset, Resolve affiche un damier. Pour revenir à Resolve, appuyez sur <kbd>F12</kbd> ou fermez la fenêtre Vitascene et répondez **Yes** à la question.

> :bulb: **Vitascene OFX est un produit distinct.** Si vous l'avez aussi installé, **Open FX** affiche 51 groupes supplémentaires dont le nom commence par « Vitascene », par exemple **Vitascene Film Look FX / Film Look**. Chaque preset y est un effet prêt à l'emploi avec le suffixe « -- Vitascene », sans fenêtre Vitascene et sans **Edit...**. Ces effets ne font pas partie de Vitascene Full ou LE (voir [Vitascene et Vitascene OFX](#vitascene-ofx)).
>
> Le Vitascene réglable se trouve toujours sous **Open FX** › **proDAD** › **Vitascene v6**. Pages produit : [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html), [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html), [proDAD pour DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

Infos produit : [proDAD pour VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | Filtre | Transition |
|---|---|---|
| Emplacement | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| Insérer | Faire glisser sur le clip | Faire glisser entre deux clips qui se chevauchent |
| Choisir le preset | Dans la fenêtre **Video Event FX**, dans la liste des presets | Dans la fenêtre de la transition, dans la liste des presets |


Il y a une entrée par groupe, par ex. **Vitascene Film Look**. Vous choisissez les presets du groupe comme preset dans VEGAS.


## <a name="F.6"></a> *F.6* Wondershare Filmora

Chaque preset apparaît comme effet distinct, classé par pack d'effets et par groupe. Ici aussi, les presets s'appliquent tels quels ; la fenêtre Vitascene ne s'ouvre pas.

| | Filtre | Transition |
|---|---|---|
| Emplacement | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| Insérer | Faire glisser sur le clip | Faire glisser entre deux clips |


> :exclamation: Pour un calcul rapide sur la carte graphique, l'option **Use GPU** doit être activée dans Filmora.


## <a name="F.7"></a> *F.7* Pinnacle Studio

Infos produit : [proDAD pour Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | Filtre | Transition |
|---|---|---|
| Emplacement | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| Insérer | Faire glisser sur le clip | Faire glisser à la fin d'un clip |
| Ouvrir | Double-clic sur la ligne magenta du clip › **Edit** | Clic droit sur la transition › **Transition effects** › **Edit** › **Edit** |


Après le retour de Vitascene, confirmez la boîte de dialogue de Studio avec **OK**.


## <a name="F.8"></a> *F.8* Carte graphique

Vitascene calcule toujours sur la carte graphique. Le fait que les images soient aussi échangées directement sur la carte graphique avec le logiciel de montage dépend du logiciel et de ses réglages :

| Logiciel de montage | Voie rapide |
|---|---|
| Adobe Premiere Pro | Moteur de rendu **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | Traitement GPU **CUDA** ou **OpenCL** |
| MAGIX | automatique |
| Wondershare Filmora | Activer **Use GPU** |
| VEGAS Pro, EDIUS, Pinnacle Studio | Échange via la mémoire principale |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Aide, infos, mises à jour

Le menu **Aide** contient :

| Commande | Action |
|---|---|
| **Manuel ...** | Ouvrir ce manuel (<kbd>F1</kbd>) |
| **À propos de Vitascene ...** | Afficher la version et la licence |
| **Activer...** / **Chargement du fichier de licence ...** | Débloquer Vitascene |
| **Mise à jour ...** | Rechercher une version plus récente |
| **Si un problème survient, envoyez-nous un E-mail...** | Préparer une demande d'assistance |
| **Ouvrir la page d'accueil Vitascene ...** | Conseils, FAQ et nouveautés |

Sur Internet :

- Questions fréquentes : [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Manuels et tutoriels : [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Contacter l'assistance : [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* Raccourcis clavier

| Touches | Action | Voir aussi |
|:---|:---|:---|
| <kbd>F12</kbd> | Enregistrer et revenir au logiciel de montage | [*F*](#F) |
| <kbd>F1</kbd> | Ouvrir le manuel | [*G*](#G) |
| <kbd>Espace</kbd> | Démarrer et arrêter la lecture | [*D.1*](#D.1) |
| <kbd>Suppr</kbd> | Supprimer l'image clé au curseur temporel | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | Agrandir / réduire l'aperçu | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Annuler | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | Enregistrer le projet | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | Ouvrir un projet | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | Quitter | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* Packs d'effets

Vitascene 6 contient 1 972 presets : 294 filtres et 1 678 transitions répartis en 20 packs d'effets.

### Filtres

| Pack | Presets | Contenu |
|---|---:|---|
| Film Look FX | 63 | Looks cinéma, looks extrêmes et vieux film |
| Art Look FX | 43 | Looks de film teintés, looks artistiques et de contraste |
| Defocus/Blur FX | 15 | Flou et bokeh |
| Photo Frame FX | 36 | Cadres photo, masques et image dans l'image |
| Lights/Reflections FX | 44 | Rayons de lumière, scintillements, étoiles, projecteur |
| Text/Logo FX | 74 | Rayons, lumière, ombre, aura et biseau pour textes et logos |
| View FX | 19 | Verre, salissures et tilt-shift |

### Transitions

| Pack | Presets | Contenu |
|---|---:|---|
| Text | 48 | Transitions avec effet de texte |
| Only IN/OUT | 172 | Effets uniquement pour l'entrée ou la sortie |
| Defocus and Blur | 25 | Transitions douces avec flou et bokeh |
| Glitch | 316 | Perturbations numériques |
| Seamless | 671 | Transitions fluides avec mouvement |
| Spectral | 153 | Spectres de couleurs et réfraction |
| Ripples | 43 | Vagues et cercles |
| Lights and Reflections | 68 | Paillettes, scintillements, lumière et rayons |
| Glow | 37 | Volets lumineux |
| Fire and Ice | 33 | Brûlure, givre, arc-en-ciel |
| Misc | 31 | Formes, radial et divers |
| Classics | 24 | Volets classiques |
| Stripe | 57 | Bandes, briques, écho, éventail, feuilles, traînées |
