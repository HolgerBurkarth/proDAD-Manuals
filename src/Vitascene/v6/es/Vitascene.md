<!-- title: Vitascene 6 -->
<!-- author: Holger Burkarth -->
<!-- version: 6.0 -->
<!-- date: 2026-12-18 -->

<!-- 
Ignore Spelling: proDAD Immendingen Gauertstr Holger Burkarth lightgray kbd Vitascene Keyframe Keyframes Timeline Overscan Bokeh Seamless Glitch Spectral Ripples OFX Resolve Filmora EDIUS NLE CUDA OpenCL Direct3D
-->

<!--
DRAFT. Translated from ../de/Vitascene.md (es). Open points are marked "TODO" (HTML comments, invisible in the PDF).
Images: generated synthetically with ../tools (strings/es.json).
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

![](./m/splash.png "Pantalla de inicio de proDAD Vitascene 6")

Vitascene es un software de efectos de luz y de vídeo. Funciona como programa independiente y como plugin en muchos programas de edición, por ejemplo Adobe Premiere Pro, DaVinci Resolve, EDIUS, MAGIX y VEGAS Pro. Vitascene se aplica como **filtro** a un clip o como **transición** entre dos clips.

Hay casi 2.000 presets listos para usar: looks de cine, desenfoque y bokeh, rayos de luz y destellos, efectos para textos y gráficos con canal alfa y cientos de transiciones, desde cortinillas, zooms y distorsiones hasta más de 300 efectos glitch. El brillo, el contraste y el color se pueden ajustar y controlar en el tiempo con fotogramas clave. Vitascene calcula en la tarjeta gráfica y muestra la vista previa en tiempo real, incluso en altas resoluciones de hasta 8K.

El manejo es sencillo: elegir un preset, ajustarlo si hace falta y listo.

Página del producto: [https://www.prodad.com/VitaScene-V5-PRO-103685.html](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

<!-- TODO: Cambiar el enlace a la página de Vitascene 6 cuando exista. Introducción basada en la página V5 PRO (estado 18/12/2026). -->

---

**Desarrollador del software:** Holger Burkarth<br>
**Autor del manual:** Holger Burkarth. Esta documentación se ha escrito con ayuda de IA.<br>
**Holger Burkarth en la red:** GitHub [https://github.com/HolgerBurkarth](https://github.com/HolgerBurkarth)

<!-- TODO: Añadir el enlace de LinkedIn de Holger. -->


<div style="page-break-after: always;"></div>

## *p.1* <a name="table-of-content"></a> Índice

+ [*p.2* Acerca de proDAD](#prodad)
+ [*p.3* Contacto y aviso legal](#contact)
+ [*p.4* Novedades de Vitascene 6](#new-features)
+ [*p.5* Requisitos del sistema](#system-requirements)
+ [*p.6* Instalación](#installation)
+ [*p.7* Activación y licencias](#activation)
+ [*p.8* Interfaz principal](#MainUI)
+ [*W* Talleres](#workshops)
+ [*A* Navegación](#A)
+ [*B* Ajustar el efecto](#B)
+ [*C* Vista previa](#C)
+ [*D* Línea de tiempo y fotogramas clave](#D)
+ [*E* Proyecto y ajustes](#E)
+ [*F* Vitascene en el programa de edición](#F)
+ [*G* Ayuda, información, actualizaciones](#G)
+ [*X.1* Atajos de teclado](#short-cuts)
+ [*X.2* Paquetes de efectos](#effect-packs)


<div style="page-break-after: always;"></div>

## *p.2* <a name="prodad"></a> Acerca de proDAD

![proDAD Logo](./m/prodad.png "proDAD Logo")

proDAD es una empresa alemana especializada en el desarrollo y la distribución de software de alta calidad para la edición de vídeo e imagen. Desde su fundación en 1990, proDAD se ha consolidado como proveedor de soluciones innovadoras para la edición de vídeo.

proDAD combina su experiencia en tecnología digital de imagen y vídeo con un desarrollo de software propio. Sus productos ofrecen herramientas para optimizar, editar y diseñar vídeos e imágenes: efectos, filtros, estabilización y mucho más. Destacan por su manejo sencillo, su alto rendimiento y su excelente calidad, y son adecuados tanto para principiantes como para profesionales.

Uno de sus puntos fuertes es la estabilización de vídeo. proDAD ha desarrollado varios procedimientos patentados que reducen eficazmente las vibraciones y ofrecen una imagen estable y profesional. Muchos profesionales del cine, la televisión y el deporte utilizan esta tecnología.

proDAD colabora estrechamente con los principales fabricantes de programas de edición. Los productos están disponibles como programas independientes, pero también se integran perfectamente como plugins en los programas de edición existentes. Editores de vídeo, cineastas, youtubers y otros creativos de todo el mundo los utilizan para crear vídeos impresionantes.


<div style="page-break-after: always;"></div>

## *p.3* <a name="contact"></a> Contacto y aviso legal

### Datos de contacto

En proDAD respondemos con gusto a todas sus preguntas sobre nuestro programa.

- **Correo electrónico:** [support@prodad.com](mailto:support@prodad.com)
- **Teléfono:** +49 (0)7462 9459 0
- **Dirección postal:** proDAD GmbH, Gauertstr. 2, 78194 Immendingen, Alemania
- **Sitio web:** [www.proDAD.com](https://www.prodad.com)
- **Formulario de contacto:** [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)

### <a name="copyright"></a> Licencia y copyright

**Vitascene** es un producto de software propietario desarrollado y distribuido por proDAD GmbH. Copyright © 2027 proDAD GmbH. Todos los derechos reservados. El uso del software está sujeto a las condiciones de licencia de proDAD GmbH. Todos los productos y marcas mencionados son marcas de sus respectivos propietarios.

### Contrato de licencia

- **Instalación:** al instalar el software, acepta las condiciones de copyright, el contrato de licencia y el procedimiento de licencia.
- **Uso:** proDAD GmbH le concede el derecho a utilizar este producto para el fin previsto en un ordenador.
- **Responsabilidad:** el alcance de la responsabilidad por cualquier reclamación se limita a la sustitución o al precio de compra del producto. proDAD GmbH y sus licenciantes no se hacen responsables de los daños derivados de la imposibilidad de utilizar este producto.
- **Documentación:** el manual se ha elaborado con el máximo cuidado; sin embargo, proDAD no asume ninguna responsabilidad por las consecuencias de indicaciones o informaciones incorrectas. Sujeto a cambios técnicos y visuales.

proDAD GmbH * Gauertstr. 2 * 78194 Immendingen * Alemania * HRB 1077


<div style="page-break-after: always;"></div>

## *p.4* <a name="new-features"></a> Novedades de Vitascene 6

Frente a Vitascene 5, la mayoría de los cambios están en el interior:

- **Más rápido gracias a la tarjeta gráfica:** Vitascene calcula ahora con Direct3D 11. Cuando el programa de edición lo permite, Vitascene intercambia las imágenes directamente en la tarjeta gráfica (p. ej. CUDA en Adobe Premiere Pro, OpenCL o CUDA en DaVinci Resolve). La vista previa y la exportación son mucho más rápidas.
- **Mayor profundidad de color:** en Premiere Pro, DaVinci Resolve y VEGAS Pro, Vitascene procesa también imágenes en coma flotante de 32 bits.
- **Nuevos programas de edición:** Vitascene funciona ahora también en Wondershare Filmora y en las versiones actuales de los programas de edición conocidos (vea [*F* Vitascene en el programa de edición](#F)).
- **Presets directamente en Premiere Pro:** los 1.972 presets están disponibles en el panel Efectos de Premiere Pro, en **Ajustes preestablecidos** › **Vitascene**, cada uno con una imagen de vista previa (vea [*F.1.1*](#F.1.1)).
- **Interfaz renovada:** diseño oscuro y más tranquilo, iconos nuevos y búsqueda en los presets.

<!-- TODO: Prüfen, ob die neue Oberfläche in 6.0 erscheint. -->


## *p.5* <a name="system-requirements"></a> Requisitos del sistema

- Windows 10 u 11, 64 bits
- Tarjeta gráfica con Direct3D 11
- Uno de los programas de edición compatibles (vea [*F*](#F))

Información actual en la página del producto: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html)

## *p.6* <a name="installation"></a> Instalación

El programa de instalación instala Vitascene y configura los plugins para todos los programas de edición que encuentra. Después, reinicie el programa de edición para que encuentre los efectos de Vitascene.

- Versión de demostración: [https://www.prodad.com/Demoversion-29812.html](https://www.prodad.com/Demoversion-29812.html)
- Actualización desde una versión anterior: [https://www.prodad.com/Upgrade-30688.html](https://www.prodad.com/Upgrade-30688.html)


## *p.7* <a name="activation"></a> Activación y licencias

### <a name="activation-steps"></a> Activar Vitascene

Tras la compra recibe un código de activación (número de serie), por correo electrónico en caso de entrega electrónica. Para desbloquear Vitascene:

> 1. Inicie Vitascene, como programa independiente o como plugin desde el programa de edición.

> 2. En el menú **Ayuda**, elija **Activar...**.

![Menú Ayuda con el comando Activar](./m/activate-menu.png)

> 3. Introduzca el código de activación y haga clic en **Activar**.

> :exclamation: Para la activación, el ordenador necesita conexión a Internet. Si falla, compruebe el código y la configuración de seguridad (p. ej. cortafuegos) e inténtelo de nuevo.

Un código de activación sirve para el programa independiente y para todos los plugins. Está activo en un ordenador. Si quiere pasar Vitascene a otro ordenador, restablezca la activación en su cuenta de cliente (vea abajo) y active Vitascene en el nuevo ordenador con el mismo código.

### <a name="account"></a> Cuenta de cliente en prodad.com

Cree una cuenta de cliente en [www.prodad.com](https://www.prodad.com) con la misma dirección de correo electrónico que usó en la compra. Confirme la cuenta mediante el enlace del correo de confirmación. Después encontrará arriba a la derecha, en **Mi cuenta** › **Mis compras**:

- todos los productos comprados con sus códigos de activación,
- junto a cada código, el botón **Restablecer activación**. Así el código vuelve a quedar libre, por ejemplo para un ordenador nuevo o reinstalado.

- Crear y confirmar una cuenta: [https://www.prodad.com/FAQ-115368.html](https://www.prodad.com/FAQ-115368.html)
- Restablecer usted mismo la activación: [https://www.prodad.com/FAQ-115367.html](https://www.prodad.com/FAQ-115367.html)
- Código perdido: [https://www.prodad.com/FAQ-115196.html](https://www.prodad.com/FAQ-115196.html)

Si el soporte le ha enviado un archivo de licencia, cárguelo con **Ayuda** › **Cargar archivo de licencia ...**.

<!-- TODO: Comprobar el diálogo de activación de la 6.0. -->

### <a name="demo-mode"></a> Reconocer la versión de demostración

Sin activación, Vitascene funciona como versión de demostración. Puede probar todos los efectos, pero el resultado en el programa de edición lleva una marca de agua. La versión de demostración se reconoce por:

- **Barra de título:** detrás del nombre del programa aparece **[no está registrado]**.
- **Ventana de información:** en **Ayuda** › **Acerca de Vitascene ...** aparece **El programa no ha sido registrado aún.** en lugar de su nombre como titular de la licencia.
- **Marca de agua** en la vista previa y en el vídeo exportado.

Tras la activación, estas indicaciones desaparecen.

### <a name="licenses"></a> Licencias: Full y LE

| | Full | LE |
|---|---|---|
| Presets | los 1.972 (294 filtros, 1.678 transiciones) | una selección (Vitascene 5: más de 320) |
| Programa independiente y plugins | sí | sí |
| DaVinci Resolve: Vitascene con ventana propia, presets ajustables | sí | no |

Los precios y el contenido exacto están en la [página del producto](https://www.prodad.com/VitaScene-V5-PRO-103685.html). Sus licencias y códigos comprados los ve en su [cuenta de cliente](#account).

### <a name="vitascene-ofx"></a> Vitascene y Vitascene OFX

Además de Vitascene (Full y LE) existe el producto independiente **Vitascene OFX** para DaVinci Resolve y VEGAS Pro. Se compra y se instala por separado.

| | Vitascene (Full, LE) | Vitascene OFX |
|---|---|---|
| Qué obtiene | un efecto que abre la ventana de Vitascene; allí elige y ajusta el preset | cada preset como efecto listo para usar en el programa de edición (51 grupos en Resolve) |
| Ajustes | preset ajustable libremente, con fotogramas clave | solo los ajustes del programa de edición, sin ventana de Vitascene |
| Programa independiente | sí | no |
| Programas de edición | todos los del capítulo [*F*](#F) | DaVinci Resolve, VEGAS Pro |
| Página del producto | [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html) | [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html) |

Este manual describe Vitascene. Los efectos listos para usar de Vitascene OFX (también llamados «Instant-FX») no forman parte de él.


<div style="page-break-after: always;"></div>

# *p.8* <a name="MainUI"></a> Interfaz principal

Vitascene se abre desde el programa de edición en una ventana propia. La versión independiente tiene la misma interfaz.

![Ventana principal](./m/mainui.png "Ventana principal de Vitascene 6 con las áreas A a G")

+ [*A* Navegación](#A): elegir áreas y páginas de Vitascene
+ [*B* Ajustar el efecto](#B): elegir presets y ajustar controles
+ [*C* Vista previa](#C): ver el resultado
+ [*D* Línea de tiempo y fotogramas clave](#D): reproducir, elegir un instante, cambios en el tiempo
+ [*E* Proyecto y ajustes](#E): barra de menús y barra de herramientas
+ [*F* Vitascene en el programa de edición](#F): insertar el efecto y volver
+ [*G* Ayuda, información, actualizaciones](#G)


<div style="page-break-after: always;"></div>

# <a name="workshops"></a> *W* Talleres

+ [*W.1* Inicio rápido](#workshop-quick-start)
+ [*W.2* Animar un filtro con fotogramas clave](#workshop-keyframes)
+ [*W.3* Ajustar una transición](#workshop-transition)
+ [*W.4* Guardar un preset propio](#workshop-own-preset)


## <a name="workshop-quick-start"></a> *W.1* Inicio rápido

Así se aplica un filtro de Vitascene a un clip. El ejemplo es Adobe Premiere Pro; en otros programas de edición, encontrará las entradas en el lugar indicado en el capítulo [*F*](#F).

> :exclamation: Los talleres usan la ventana de Vitascene. En DaVinci Resolve, use para ello el efecto **Vitascene v6** (vea [*F.4*](#F.4)). En Wondershare Filmora, elija los presets directamente en el programa de edición y no los ajuste más (vea [*F.6*](#F.6)).

> :bulb: En Premiere Pro es aún más rápido: arrastre un preset directamente desde **Ajustes preestablecidos** › **Vitascene** al clip (vea [*F.1.1*](#F.1.1)).

> 1. Arrastre el efecto **Vitascene** desde los efectos de vídeo (carpeta **proDAD**) a un clip de la línea de tiempo.

> 2. Abra Vitascene con el botón de los controles de efectos del clip.

> 3. Arriba, en la lista de presets, elija un grupo, p. ej. **Film Look**. Un clic en una miniatura muestra el efecto al instante en la [*C* Vista previa](#C).

![](./m/workshop-quickstart-2.png "Elegir un preset")

> :bulb: Con el campo de búsqueda sobre los presets encontrará efectos por su nombre, p. ej. «Heart».

> 4. Ajuste el efecto si hace falta, p. ej. el brillo o la intensidad (vea [*B* Ajustar el efecto](#B)).

> 5. Vuelva con <kbd>F12</kbd> o con el botón **Volver al programa de edición**. Vitascene guarda los ajustes automáticamente en el clip.

![](./m/workshop-quickstart-3.png "Volver al programa de edición")

Para cambiar el efecto más tarde, vuelva a abrir Vitascene desde los controles de efectos del clip.


<div style="page-break-after: always;"></div>

## <a name="workshop-keyframes"></a> *W.2* Animar un filtro con fotogramas clave

Un efecto no tiene que ser igual durante toda su duración. Con fotogramas clave puede, por ejemplo, hacerlo aparecer poco a poco. Ejemplo: rayos de luz (**Rays**) que se intensifican detrás de un título.

> 1. Aplique Vitascene al clip y elija un preset del grupo **Text/Logo + Rays** (vea [*W.1*](#workshop-quick-start)).

> 2. Active **Fotogramas clave** debajo de la línea de tiempo.

![](./m/workshop-keyframes-1.png "Activar fotogramas clave")

> 3. Coloque el cursor de tiempo al principio. Arrastre el control de la intensidad de los rayos a un valor bajo. Vitascene crea automáticamente un fotograma clave en ese punto.

> 4. Coloque el cursor de tiempo más o menos en el centro y arrastre el mismo control a un valor alto. Se crea un segundo fotograma clave.

![](./m/workshop-keyframes-2.png "Dos fotogramas clave en la línea de tiempo")

> 5. Reproduzca el efecto (<kbd>Espacio</kbd> o botón de reproducción). Los rayos se intensifican de forma continua entre los dos fotogramas clave.

> 6. Vuelva al programa de edición con <kbd>F12</kbd>.

> :bulb: Para eliminar un fotograma clave, coloque el cursor de tiempo sobre él y pulse <kbd>Supr</kbd>. Más información en [*D.3*](#D.3).


<div style="page-break-after: always;"></div>

## <a name="workshop-transition"></a> *W.3* Ajustar una transición

> 1. Arrastre **Vitascene** desde las transiciones del programa de edición entre dos clips (vea [*F*](#F)).

> 2. Abra Vitascene desde los ajustes de la transición.

> 3. Elija un grupo en **Transition Group**, p. ej. **Shape Wipes**, y haga clic en un preset.

![](./m/workshop-transition-1.png "Elegir un preset de transición")

> 4. Reproduzca la transición en la vista previa. En la línea de tiempo verá cómo el clip A pasa al clip B.

> 5. Cambie, por ejemplo, el color de la luz o la suavidad del borde con los controles (vea [*B*](#B)).

> 6. Vuelva al programa de edición con <kbd>F12</kbd>.

> :exclamation: La duración de la transición la determina el programa de edición. Cámbiela allí, no en Vitascene.


## <a name="workshop-own-preset"></a> *W.4* Guardar un preset propio

Cuando haya ajustado un efecto a su gusto, guárdelo como preset propio y reutilícelo en otros clips.

> 1. Termine de ajustar el efecto.

> 2. Guárdelo en la lista de presets como preset nuevo y póngale un nombre.

> 3. En otro clip, encontrará el preset en la misma lista y lo aplicará con un clic.


<div style="page-break-after: always;"></div>

# <a name="A"></a> *A* Navegación

![](./m/ui-a.png "Navegación")

A la izquierda de la ventana elige en qué está trabajando. La navegación muestra Vitascene, a elegir, como:

- **Barra de navegación:** las páginas en el orden habitual de trabajo.
- **Vista de árbol:** todos los elementos del efecto actual en forma de árbol.

El cambio se hace en la parte inferior de la navegación.

+ [*A.1* Áreas](#A.1)
+ [*A.2* Atrás y adelante](#A.2)


## <a name="A.1"></a> *A.1* Áreas

| Área | Para qué |
|---|---|
| **Plantillas de filtro** | Elegir presets (en una transición, los presets de transición) |
| **Vídeo A** / **Vídeo B** | Origen del efecto; en el programa de edición, el vídeo del clip |
| **Filtro** | Los controles del efecto propiamente dicho, vea [*B*](#B) |
| **Corrección del color** | Brillo, contraste, saturación, tono, gamma |
| **Vista previa** | Crear una vista previa calculada, vea [*C.3*](#C.3) |
| **Exportar** | Exportar una animación o imágenes sueltas, vea [*E.2*](#E.2) |
| **Ajustes** | Vea [*E.3*](#E.3) |
| **Últimos proyectos** | Abrir un proyecto anterior |


## <a name="A.2"></a> *A.2* Atrás y adelante

Como en un navegador web, con **Anterior** y **Siguiente** salta entre las últimas páginas visitadas. Ambos comandos están en el menú **Herramientas**.


<div style="page-break-after: always;"></div>

# <a name="B"></a> *B* Ajustar el efecto

![](./m/ui-b.png "Presets y controles")

Arriba ve los presets y debajo los controles del efecto elegido. Cada preset es un efecto completo; los controles lo modifican.

+ [*B.1* Elegir un preset](#B.1)
+ [*B.2* Usar los controles](#B.2)
+ [*B.3* Origen: Vídeo A y Vídeo B](#B.3)
+ [*B.4* Corrección de color](#B.4)
+ [*B.5* Suspender el efecto](#B.5)


## <a name="B.1"></a> *B.1* Elegir un preset

- Con la lista de arriba elige un grupo, p. ej. **Film Look** o **Sparkle**. La flecha de al lado lleva al grupo superior.
- Un clic en una miniatura aplica el preset. El preset elegido tiene un marco de color.
- El campo de búsqueda encuentra presets por su nombre.
- Con el botón de arriba a la derecha elige la vista de la lista (iconos grandes o pequeños, lista).

> :bulb: Debajo de los presets hay un control **Especialización**. Reúne los controles más importantes del preset elegido, sin tener que cambiar de página.


## <a name="B.2"></a> *B.2* Usar los controles

![](./m/slider.png "Control con campos para mínimo, valor inicial y máximo")

Junto al control deslizante, cada ajuste tiene tres botones y un campo numérico:

- **Arrastrar el control:** cambiar el valor de forma aproximada.
- **Botón izquierdo y derecho:** salta al valor habitual más pequeño o más grande.
- **Botón central (p. ej. «0 %» o «Neutral»):** devuelve el control a su valor inicial.
- **Campo numérico:** escribir el valor exacto; las flechitas de al lado lo cambian paso a paso.

Si **Fotogramas clave** está activado, cada cambio crea un fotograma clave en el instante actual (vea [*D.3*](#D.3)).


## <a name="B.3"></a> *B.3* Origen: Vídeo A y Vídeo B

En el programa de edición, **Vídeo A** es el clip sobre el que está el filtro. En una transición, **Vídeo A** es el primer clip y **Vídeo B** el segundo. Normalmente no tiene que ajustar nada aquí.

En **Tipo de relleno** puede usar, en lugar del vídeo, un color único (**Unicolor**) o una **Imagen / Animación**, p. ej. para aplicar un efecto a un logotipo.


## <a name="B.4"></a> *B.4* Corrección de color

Con **Brillo**, **Contraste**, **Saturación**, **Tonalidad** y **Gamma** adapta el resultado a su vídeo. El botón central **Neutral** restablece cada valor.


## <a name="B.5"></a> *B.5* Suspender el efecto

Mantenga pulsado el botón **Suspender efecto** sobre la vista previa para ver el vídeo sin el efecto. Así compara rápidamente el antes y el después.


<div style="page-break-after: always;"></div>

# <a name="C"></a> *C* Vista previa

![](./m/ui-c.png "Vista previa")

La vista previa muestra el resultado en el instante actual. Encima aparecen la posición de tiempo y el nombre del preset elegido.

+ [*C.1* Tamaño de visualización](#C.1)
+ [*C.2* Calidad de visualización](#C.2)
+ [*C.3* Vista previa calculada](#C.3)


## <a name="C.1"></a> *C.1* Tamaño de visualización

El campo con el porcentaje en la barra de herramientas (p. ej. **50%**) determina el tamaño de la imagen mostrada. También puede cambiar el tamaño con <kbd>+</kbd> y <kbd>-</kbd>.


## <a name="C.2"></a> *C.2* Calidad de visualización

En el menú **Ver** elija entre **Baja - rápida**, **Media**, **Buena** y **Alta calidad - Resultado final**. Una calidad menor hace la vista previa más fluida; no influye en el resultado del programa de edición.


## <a name="C.3"></a> *C.3* Vista previa calculada

Si un efecto es demasiado complejo para reproducirse con fluidez, calcule una animación de vista previa con **Vista previa** en la navegación. Después se reproduce a velocidad completa.


<div style="page-break-after: always;"></div>

# <a name="D"></a> *D* Línea de tiempo y fotogramas clave

![](./m/ui-d.png "Reproducción y línea de tiempo")

+ [*D.1* Reproducción](#D.1)
+ [*D.2* Línea de tiempo](#D.2)
+ [*D.3* Fotogramas clave](#D.3)


## <a name="D.1"></a> *D.1* Reproducción

El botón central inicia y detiene la reproducción; los dos exteriores saltan al principio o al final. La línea inferior muestra la posición actual, la velocidad de fotogramas alcanzada y el rango reproducido, p. ej. «Play: 1,43 (46 fps) de 0,0 a 2,0».


## <a name="D.2"></a> *D.2* Línea de tiempo

La línea de tiempo representa la duración del efecto. La línea vertical roja es el cursor de tiempo; arrástrela para elegir un instante. Las dos marcas de los extremos limitan el rango que se reproduce.

> :exclamation: En el programa de edición, la duración la determina el clip o la transición. No se puede cambiar en Vitascene.


## <a name="D.3"></a> *D.3* Fotogramas clave

Con los fotogramas clave cambia un efecto a lo largo del tiempo.

- **Activar:** marque **Fotogramas clave** debajo de la línea de tiempo.
- **Crear:** coloque el cursor de tiempo en el instante deseado y cambie un control. El fotograma clave aparece como un rombo en la línea de tiempo.
- **Cambiar:** coloque el cursor de tiempo sobre el fotograma clave y mueva el control.
- **Eliminar:** coloque el cursor de tiempo sobre el fotograma clave y pulse <kbd>Supr</kbd>.

Entre dos fotogramas clave, Vitascene calcula los valores por sí mismo, de modo que el efecto cambia de forma uniforme. Si **Fotogramas clave** está desactivado, cada cambio se aplica a toda la duración.

El taller [*W.2*](#workshop-keyframes) muestra un ejemplo paso a paso.


<div style="page-break-after: always;"></div>

# <a name="E"></a> *E* Proyecto y ajustes

![](./m/ui-e.png "Barra de menús y barra de herramientas")

+ [*E.1* Proyecto](#E.1)
+ [*E.2* Exportar](#E.2)
+ [*E.3* Ajustes](#E.3)
+ [*E.4* Deshacer y rehacer](#E.4)


## <a name="E.1"></a> *E.1* Proyecto

En el programa de edición, Vitascene guarda sus ajustes en el clip. Solo necesita un proyecto propio si quiere conservar o compartir un efecto. Los comandos están en el menú **Archivo** y en la barra de herramientas:

| Comando | Función |
|---|---|
| **Nuevo proyecto** | Empezar con un efecto vacío |
| **Abrir ...** | Cargar un proyecto de Vitascene guardado |
| **Guardar** / **Guardar como ...** | Guardar el proyecto |
| **Agregar proyecto ...** | Añadir otro proyecto al final |
| **Volver al programa de edición** | Guardar y volver al programa de edición (<kbd>F12</kbd>) |


## <a name="E.2"></a> *E.2* Exportar

En **Exportar** saca el efecto como **Animación** (archivo de vídeo) o como **Imagen a imagen** (secuencia de imágenes). Es útil para usar un efecto fuera del programa de edición, p. ej. como fondo. En el uso normal como plugin, el programa de edición se encarga del render, así que no hace falta exportar.


## <a name="E.3"></a> *E.3* Ajustes

### <a name="E.3.1"></a> *E.3.1* Rutas de búsqueda para imágenes y animaciones

Los proyectos no contienen las imágenes y animaciones utilizadas, solo su ruta. Si abre un proyecto en otro ordenador, Vitascene busca los archivos que faltan en las carpetas indicadas aquí. Con **Nuevo** añade una carpeta y con **Eliminar** la elimina.

> :exclamation: No se buscan subcarpetas.


## <a name="E.4"></a> *E.4* Deshacer y rehacer

<kbd>Ctrl</kbd>+<kbd>Z</kbd> deshace el último paso; **Restablecer** en el menú **Edición** lo recupera.


<div style="page-break-after: always;"></div>

# <a name="F"></a> *F* Vitascene en el programa de edición

Vitascene funciona igual en todos los programas de edición:

1. Colocar el **filtro** de Vitascene en un clip o la **transición** de Vitascene entre dos clips.
2. Abrir Vitascene desde los controles de efectos.
3. Elegir un preset y ajustarlo.
4. Volver con <kbd>F12</kbd>. Los ajustes quedan guardados en el clip.

Las siguientes secciones muestran dónde están las entradas.

+ [*F.1* Adobe Premiere Pro](#F.1)
  + [*F.1.1* Presets en el panel Efectos](#F.1.1)
+ [*F.2* Grass Valley EDIUS](#F.2)
+ [*F.3* MAGIX Video Pro X y Video deluxe](#F.3)
+ [*F.4* DaVinci Resolve](#F.4)
+ [*F.5* VEGAS Pro](#F.5)
+ [*F.6* Wondershare Filmora](#F.6)
+ [*F.7* Pinnacle Studio](#F.7)
+ [*F.8* Tarjeta gráfica](#F.8)

> :bulb: Las versiones compatibles de los programas de edición figuran en la vista general [Plugins por programa de edición](https://www.prodad.com/Plug-ins-je-Schnittprogramm-115168.html).

El procedimiento es el mismo en todos los programas. Solo cambian los nombres de las ventanas y menús, que figuran en la tabla de cada programa.

**Como filtro**

![](./m/f-filter.png "Vitascene como filtro")

1. En la ventana de efectos del programa de edición, abrir el grupo (**Ubicación** en la tabla).
2. Arrastrar **Vitascene** al clip (**Insertar**).
3. Abrir la ventana de Vitascene en los controles de efectos (**Abrir**).

**Como transición**

![](./m/f-transition.png "Vitascene como transición")

1. En la ventana de efectos, abrir el grupo de transiciones.
2. Arrastrar **Vitascene** entre dos clips.
3. Abrir la ventana de Vitascene en los ajustes de la transición.

> :exclamation: En DaVinci Resolve, en el paso 2 elija el efecto **Vitascene v6** en **Open FX** › **proDAD** (vea [*F.4*](#F.4)). En Wondershare Filmora no existe el paso 3; allí cada preset es un efecto propio (vea [*F.6*](#F.6)).

<!-- TODO: Menünamen der Hosts in der jeweiligen Sprache prüfen (derzeit Englisch). -->


<div style="page-break-after: always;"></div>

## <a name="F.1"></a> *F.1* Adobe Premiere Pro

Información del producto: [proDAD para Adobe](https://www.prodad.com/Plug-ins-fuer-Adobe-115160.html)

### <a name="F.1.1"></a> *F.1.1* Presets en el panel Efectos

En Premiere Pro encontrará todos los presets de Vitascene directamente en el panel **Efectos**, en **Ajustes preestablecidos** › **Vitascene**, cada uno con una imagen de vista previa. Así ve enseguida cómo queda un preset y lo aplica al clip con un solo arrastre. Para ello no necesita la ventana de Vitascene.

**Presets de filtro**

![](./m/f-premiere-presets-filter.png "Presets de filtro en Premiere Pro")

1. En el panel **Efectos**, abra la carpeta **Ajustes preestablecidos** › **Vitascene**.
2. En **Filtros**, abra un grupo, p. ej. **Look película**.
3. Arrastre el preset al clip.

<div style="page-break-after: always;"></div>

**Presets de transición**

![](./m/f-premiere-presets-transition.png "Presets de transición en Premiere Pro")

1. En el panel **Efectos**, abra la carpeta **Ajustes preestablecidos** › **Vitascene**.
2. En **Transiciones**, abra un grupo, p. ej. **Cortinillas de resplandor**.
3. Arrastre el preset al corte entre dos clips.

Las carpetas corresponden a los grupos de la ventana de Vitascene. Un preset de filtro añade el efecto **Vitascene**; un preset de transición, la transición **Vitascene Transition**. En una transición también puede cambiar el grupo y el preset directamente en los **Controles de efectos**. Si después abre la ventana de Vitascene (vea [*F.1.2*](#F.1.2)), el preset elegido ya está seleccionado y puede ajustarlo.

> :bulb: Con el campo de búsqueda de la parte superior del panel **Efectos** también encuentra un preset por su nombre, p. ej. «Glow Wipe».

### <a name="F.1.2"></a> *F.1.2* Insertar y abrir el efecto Vitascene

| | Filtro | Transición |
|---|---|---|
| Ubicación | **Efectos** › **Efectos de vídeo** › **proDAD** | **Efectos** › **Transiciones de vídeo** › **proDAD** |
| Insertar | Arrastrar al clip | Arrastrar entre dos clips |
| Abrir | **Controles de efectos** › Vitascene › **Configurar** | Hacer clic en la transición › **Controles de efectos** › **Personalizar** |


## <a name="F.2"></a> *F.2* Grass Valley EDIUS

Información del producto: [proDAD para EDIUS](https://www.prodad.com/Plug-ins-fuer-EDIUS-115164.html)

| | Filtro | Transición |
|---|---|---|
| Ubicación | **Effect** › **Video Filters** › **proDAD** | **Effect** › **Transitions** › **proDAD** |
| Insertar | Arrastrar al clip | Arrastrar entre dos clips |
| Abrir | Doble clic en la entrada de la **Information palette** | Doble clic en la entrada de la **Information palette** |


Cada cambio en Vitascene aparece al instante también en la vista previa de EDIUS.


## <a name="F.3"></a> *F.3* MAGIX Video Pro X y Video deluxe

Información del producto: [proDAD para MAGIX](https://www.prodad.com/Plug-ins-fuer-MAGIX-115159.html)

| | Filtro | Transición |
|---|---|---|
| Ubicación | **Effects** › **proDAD** | **Fades** › **Additional fades** |
| Insertar | Seleccionar el clip y hacer clic en **Vitascene** | Arrastrar a la transición de dos clips superpuestos |
| Abrir | Se inicia directamente | Clic derecho en la transición › **Settings** |


## <a name="F.4"></a> *F.4* DaVinci Resolve

Información del producto: [proDAD para DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

En Resolve, el efecto de Vitascene se llama **Vitascene v6**. Es un contenedor: su botón **Edit...** abre la ventana de Vitascene, donde elige y ajusta el preset.

| | Filtro | Transición |
|---|---|---|
| Ubicación | Página **Edit** › **Effects** › **Open FX** › **Filters** › **proDAD** › **Vitascene v6** | Página **Edit** › **Effects** › **Open FX** › **Transitions** › **proDAD** › **Vitascene v6** |
| Insertar | Arrastrar al clip | Arrastrar al corte entre dos clips (recortar antes los clips para que haya material para la transición) |
| Abrir | **Inspector** › **Effects** › **Open FX** › **Customize Effect** › **Edit...** | Hacer clic en la transición › **Inspector** › **Transition** › **Effects - Vitascene v6** › **Edit...** |

Hasta que elija un preset, Resolve muestra un patrón de tablero de ajedrez. Para volver a Resolve, pulse <kbd>F12</kbd> o cierre la ventana de Vitascene y responda **Yes** a la pregunta.

> :bulb: **Vitascene OFX es un producto independiente.** Si también lo ha instalado, en **Open FX** verá 51 grupos más cuyo nombre empieza por «Vitascene», por ejemplo **Vitascene Film Look FX / Film Look**. En ellos cada preset es un efecto listo para usar con el sufijo «-- Vitascene», sin ventana de Vitascene y sin **Edit...**. Estos efectos no forman parte de Vitascene Full ni LE (vea [Vitascene y Vitascene OFX](#vitascene-ofx)).
>
> El Vitascene ajustable se encuentra siempre en **Open FX** › **proDAD** › **Vitascene v6**. Páginas del producto: [Vitascene](https://www.prodad.com/VitaScene-V5-PRO-103685.html), [Vitascene OFX](https://www.prodad.com/Vitascene-OFX-111089.html), [proDAD para DaVinci Resolve](https://www.prodad.com/Plug-ins-fuer-DaVinci-Resolve-115161.html)

## <a name="F.5"></a> *F.5* VEGAS Pro

Información del producto: [proDAD para VEGAS Pro](https://www.prodad.com/Plug-ins-fuer-VEGAS-Pro-115162.html)

| | Filtro | Transición |
|---|---|---|
| Ubicación | **Video FX** › **Vitascene FX** | **Transitions** › **Vitascene FX** |
| Insertar | Arrastrar al clip | Arrastrar entre dos clips superpuestos |
| Elegir preset | En la ventana **Video Event FX**, de la lista de presets | En la ventana de la transición, de la lista de presets |


Hay una entrada por grupo, p. ej. **Vitascene Film Look**. Los presets del grupo se eligen en VEGAS como preset.


## <a name="F.6"></a> *F.6* Wondershare Filmora

Cada preset aparece como efecto propio, ordenado por paquete de efectos y grupo. También aquí los presets se aplican tal cual; la ventana de Vitascene no se abre.

| | Filtro | Transición |
|---|---|---|
| Ubicación | **Effects** › **Vitascene …** | **Transitions** › **Vitascene …** |
| Insertar | Arrastrar al clip | Arrastrar entre dos clips |


> :exclamation: Para el cálculo rápido en la tarjeta gráfica, **Use GPU** debe estar activado en Filmora.


## <a name="F.7"></a> *F.7* Pinnacle Studio

Información del producto: [proDAD para Pinnacle](https://www.prodad.com/Plug-ins-fuer-Pinnacle-115165.html)

| | Filtro | Transición |
|---|---|---|
| Ubicación | **Effects** › **proDAD** › **Vitascene** | **Transitions** › **proDAD** › **Vitascene** |
| Insertar | Arrastrar al clip | Arrastrar al final de un clip |
| Abrir | Doble clic en la línea magenta del clip › **Edit** | Clic derecho en la transición › **Transition effects** › **Edit** › **Edit** |


Al volver de Vitascene, confirme el diálogo de Studio con **OK**.


## <a name="F.8"></a> *F.8* Tarjeta gráfica

Vitascene calcula siempre en la tarjeta gráfica. Que las imágenes se intercambien además directamente en la tarjeta gráfica con el programa de edición depende del programa y de sus ajustes:

| Programa de edición | Vía rápida |
|---|---|
| Adobe Premiere Pro | Motor de render **Mercury Playback Engine GPU Acceleration (CUDA)** |
| DaVinci Resolve | Procesamiento GPU **CUDA** u **OpenCL** |
| MAGIX | automático |
| Wondershare Filmora | Activar **Use GPU** |
| VEGAS Pro, EDIUS, Pinnacle Studio | Intercambio a través de la memoria principal |


<div style="page-break-after: always;"></div>

# <a name="G"></a> *G* Ayuda, información, actualizaciones

En el menú **Ayuda** encontrará:

| Comando | Función |
|---|---|
| **Manual ...** | Abrir este manual (<kbd>F1</kbd>) |
| **Acerca de Vitascene ...** | Mostrar versión y licencia |
| **Activar...** / **Cargar archivo de licencia ...** | Desbloquear Vitascene |
| **Servicio de actualización ...** | Buscar una versión más reciente |
| **Envíe un e-mail al servicio de asistencia ...** | Preparar una solicitud de soporte |
| **Abrir el sitio Web de Vitascene ...** | Consejos, preguntas frecuentes y novedades |

En Internet:

- Preguntas frecuentes: [https://www.prodad.com/FAQs-29921.html](https://www.prodad.com/FAQs-29921.html)
- Manuales y tutoriales: [https://www.prodad.com/Anleitungen-29870.html](https://www.prodad.com/Anleitungen-29870.html)
- Contactar con soporte: [https://www.prodad.com/Contacting-proDAD-29758.html](https://www.prodad.com/Contacting-proDAD-29758.html)


<div style="page-break-after: always;"></div>

# ⌨️ <a name="short-cuts"></a> *X.1* Atajos de teclado

| Teclas | Función | Vea también |
|:---|:---|:---|
| <kbd>F12</kbd> | Guardar y volver al programa de edición | [*F*](#F) |
| <kbd>F1</kbd> | Abrir el manual | [*G*](#G) |
| <kbd>Espacio</kbd> | Iniciar y detener la reproducción | [*D.1*](#D.1) |
| <kbd>Supr</kbd> | Eliminar el fotograma clave en el cursor de tiempo | [*D.3*](#D.3) |
| <kbd>+</kbd> ; <kbd>-</kbd> | Ampliar / reducir la vista previa | [*C.1*](#C.1) |
| <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Deshacer | [*E.4*](#E.4) |
| <kbd>Ctrl</kbd>+<kbd>S</kbd> | Guardar el proyecto | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>O</kbd> | Abrir un proyecto | [*E.1*](#E.1) |
| <kbd>Ctrl</kbd>+<kbd>Q</kbd> | Salir | |


<div style="page-break-after: always;"></div>

# <a name="effect-packs"></a> *X.2* Paquetes de efectos

Vitascene 6 contiene 1.972 presets: 294 filtros y 1.678 transiciones en 20 paquetes de efectos.

### Filtros

| Paquete | Presets | Contenido |
|---|---:|---|
| Film Look FX | 63 | Looks de cine, looks extremos y película antigua |
| Art Look FX | 43 | Looks de película tintados, artísticos y de contraste |
| Defocus/Blur FX | 15 | Desenfoque y bokeh |
| Photo Frame FX | 36 | Marcos de foto, máscaras e imagen en imagen |
| Lights/Reflections FX | 44 | Rayos de luz, destellos, estrellas, foco |
| Text/Logo FX | 74 | Rayos, luz, sombra, aura y bisel para textos y logotipos |
| View FX | 19 | Cristal, suciedad y tilt-shift |

### Transiciones

| Paquete | Presets | Contenido |
|---|---:|---|
| Text | 48 | Transiciones con efecto de texto |
| Only IN/OUT | 172 | Efectos solo para entrar o salir |
| Defocus and Blur | 25 | Transiciones suaves con desenfoque y bokeh |
| Glitch | 316 | Distorsiones digitales |
| Seamless | 671 | Transiciones fluidas con movimiento |
| Spectral | 153 | Espectros de color y refracción |
| Ripples | 43 | Ondas y círculos |
| Lights and Reflections | 68 | Purpurina, destellos, luz y rayos |
| Glow | 37 | Cortinillas luminosas |
| Fire and Ice | 33 | Quemado, escarcha, arcoíris |
| Misc | 31 | Formas, radial y varios |
| Classics | 24 | Cortinillas clásicas |
| Stripe | 57 | Franjas, ladrillos, eco, abanico, hojas, estelas |
