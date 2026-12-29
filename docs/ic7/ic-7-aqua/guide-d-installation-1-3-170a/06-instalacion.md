# 1 Instalación

## 1.1 Concienciación sobre la seguridad y la instalación

La entrega del convertidor incluye una guía de instalación rápida y una guía de seguridad. Antes de la instalación del convertidor, lea todas las directrices y precauciones de seguridad de la guía de seguridad (BH319740379644). Para obtener más información sobre la ciberseguridad, consulte _Características de seguridad_ de la _Guía de aplicación HVACR de la serie iC7_ (AB528130368657) o la _Guía de aplicación Aqua de la serie iC7_ (AB493837940842). Es posible acceder a documentación adicional, incluida una guía de diseño y una guía de aplicación, escaneando el código QR de la portada.

## 1.2 Herramientas necesarias

- Elemento de elevación

- Cinta métrica

- Llave con alargaderas y vasos de 8, 17 y 19 mm

- Destornilladores Torx y ranurados (T15, T20, T25, T30, T40, T50, SL1 y SL2)

- Engastador de cables

- Punzón de chapa metálica o tenazas para la placa de entrada de cables

## 1.3 Vericación del envío y del contenido

Asegúrese de que los elementos suministrados y la información de las etiquetas de los productos se correspondan con la confirmación del pedido. La etiqueta del producto se encuentra en la parte superior del convertidor. Utilice un lector de códigos de barras compatible con Data Matrix ECC 200 para obtener el código de modelo, el código numérico, el número de serie y la fecha de fabricación del código 2D de la etiqueta del producto.

![](_img/p0026-14.png){width=683px}

Figura **1: Ejemplo de una etiqueta de producto**

- 1 Código de modelo (el código 2D muestra el código de 2 Código numérico, número de serie y fecha de fabricación modelo completo) (YYWW)

- 3 Potencia nominal 4 Tensión de entrada y salida, frecuencia e intensidad 5 Código de conformidad utilizado en el certificado 6 Código 2D 7 Tipo de bastidor 8 Tipo de tarjeta de control

<span id="page-27"></span>

## 1.4 Instalación conforme con EMC

Para una instalación conforme con EMC, consulte la guía de diseño y siga las instrucciones para la instalación eléctrica.

- Utilice cables apantallados para la salida del motor (se aceptan cables no apantallados en conductos de metal), CC y cableado de control.

- Conecte la pantalla a las protecciones en ambos extremos. Si los puntos de conexión de la pantalla tienen una diferencia de potencial de tensión, conecte un cable ecualizador de baja impedancia en paralelo al cable apantallado. De lo contrario, interrumpa la conexión de la pantalla en un extremo para evitar lazos de corriente a tierra.

- Asegúrese de que los cables de CC sean lo más cortos posible para reducir el nivel de interferencias de todo el sistema.

- Si fuera posible, deje un espacio libre mínimo de 200 mm (7,9 in) entre los cables de entrada de alimentación, de motor y de control.

- Derive las corrientes a través de la pantalla del cable de motor de vuelta a la unidad utilizando una placa EMC con abrazaderas de cables o prensacables. Asegúrese de que la placa EMC y el chasis del convertidor de frecuencia hagan buen contacto eléctrico a través de los tornillos de montaje.

- Las piezas identificadas con ( ! ) deben estar instaladas. Consulte el paso 4 de la sección _Ilustraciones_ .

### AVISO

#### LÍMITES DE EMISIONES EMC

Este convertidor puede afectar a la recepción de radio y no cumple con los límites de emisiones para la categoría C1. Con el filtro RFI desconectado, el convertidor cumple los límites de la categoría C4, pero no los de la categoría C2.

- No usar en zonas residenciales.

- Póngase en contacto con Danfoss para obtener asistencia relacionada con la conformidad con C4.

## 1.5 Instalación del convertidor

**ADVERTENCIA**

#### RIESGO DE DESCARGA

Tocar un terminal o un enchufe de conexión de CC, red o motor no cubiertos puede provocar lesiones graves o incluso la muerte.

- Todas las cubiertas de protección de los conectores y terminales del motor, la alimentación de red y las conexiones de CC deben instalarse dentro de un alojamiento IP20 para así obtener una clasificación de protección IP20. Si las cubiertas de los conectores y terminales no están instaladas, la clasificación de protección se considera IP00.

La ubicación de la instalación es importante. La intensidad de salida máxima está disponible cuando se cumplen las siguientes condiciones de instalación. Para temperaturas y altitudes fuera de estos intervalos, consulte los apartados dedicados a la _Reducción de potencia_ en la Guía de diseño.

- Temperatura máxima del aire circundante: 40<sup>º</sup> C (104<sup>º</sup> F) en sobrecarga baja o 50<sup>º</sup> C (122<sup>º</sup> F) en sobrecarga alta.

- Temperatura mínima del aire circundante: -30<sup>º</sup> C (-22<sup>º</sup> F).

- Altitud <1000 m (3280 pies) sobre el nivel del mar.

   1. Identifique el tipo de bastidor y tarjeta de control. Consulte Figura <u>1.</u>

   2. Asegúrese de que el entorno de funcionamiento y la instalación eléctrica cumplan las siguientes normas:

      - a. Grado 2 de contaminación/sin acondicionamiento en interiores.

      - b. Categoría de sobretensión 3.

   3. Revise el diagrama de cableado según el tipo de tarjeta de control. Consulte el paso 1 de la sección _Ilustraciones_ .

<span id="page-28"></span>

Todos los cableados deben cumplir las normas nacionales y locales sobre requisitos de sección transversal y temperatura ambiente. Las conexiones flojas pueden provocar fallos o una reducción del rendimiento en el equipo. Apriete los terminales de acuerdo con el valor de par de apriete correcto indicado en el paso 7 de la sección _Ilustraciones_ .

4. Revise las especificaciones de los fusibles. Consulte el paso 2 de la sección _Ilustraciones_ .

Este producto es adecuado para su uso en un circuito capaz de proporcionar hasta 100 kA de intensidad nominal de cortocircuito (SCCR) respecto al valor nominal de tensión del convertidor de frecuencia. Para obtener más información, consulte la etiqueta del producto. Para conocer la intensidad nominal de cortocircuito de las variantes con seccionador integrado o magnetotérmico/combinado con controlador de motor, consulte la guía de diseño. Para instalaciones IEC con fusibles semiconductores, utilice una protección de circuito adecuada de acuerdo con las normas nacionales.

5. Revise las especificaciones del cable de alimentación. Consulte el paso 3 de la sección _Ilustraciones_ .

Utilice un cable de cobre con una clasificación mínima de 70<sup>°</sup> C (158<sup>°</sup> F) para las protecciones Fx02-Fx07 y una clasificación de 90<sup>°</sup> C (194<sup>°</sup> F) para las protecciones Fx08. Para el cable de aluminio, consulte la guía de diseño.

6. Instale el convertidor de frecuencia siguiendo los pasos numerados en la sección Ilustraciones. Ciertas ilustraciones/pasos hacen referencia a un tipo de bastidor determinado y se identifican como tales. Si la ilustración o el paso son válidos para todas las versiones, el segundo carácter del tipo de bastidor se sustituye por una x; por ejemplo, Fx06 indica FA06, FB06 y FK06.

   - a. Acople los componentes de la bolsa de accesorios al convertidor. Consulte el paso 4 de la sección _Ilustraciones_ .

   - b. Monte el convertidor sobre o contra una superficie de montaje sólida y no combustible, como por ejemplo una superficie de hormigón o metal. Consulte el paso 5 de la sección _Ilustraciones_ . Asegúrese de que la refrigeración sea adecuada dejando el espacio libre (C) necesario por encima y por debajo del convertidor.

   - c. Para los bastidores FB06-FB08 y FK06-FK08, retire la placa de entrada de cables de la base del convertidor. Prepare la placa de entrada de cables como se muestra en el paso 6 de la sección _Ilustraciones_ . Para terminar, vuelva a instalar la placa de entrada de cables.

Algunas placas de entrada de cables vienen con orificios pretaladrados.

Para los bastidores FB06–FB08, la junta que se instala alrededor de la placa de entrada de cables, que se muestra en el paso 6.4 de la sección _Ilustraciones_ , se encuentra en la bolsa de accesorios.

   - d. Instale y conecte el cableado del motor, de alimentación de red y de conexión a tierra como se muestra en el paso 7 de la sección _Ilustraciones_ . Para los bastidores FB06–FB08, inserte el cable pelado hasta que el aislamiento del cable toque la pared de plástico (A) como se muestra en el paso 7.6 de la sección _Ilustraciones_ .

   - e. Instale el cableado de control. Consulte el paso 8 de la sección _Ilustraciones_ .

   - f. Coloque los cables de control por el lado izquierdo del convertidor. Asegure los cables de control utilizando los puntos de sujeción sombreados como se muestra en el paso 9 de la sección _Ilustraciones_ .

7. Fije firmemente la cubierta al convertidor.

8. Realice el primer accionamiento y ajuste el motor. Consulte la _Guía de aplicación de iC7-Aqua_ o la _Guía de aplicación de iC7HVACR_ .

9. Configure el fieldbus. Consulte la guía de funcionamiento del fieldbus correspondiente de iC7.

<span id="page-29"></span>

## 1.6 Seguridad funcional (Safe Torque Off)

El convertidor se envía con todas las entradas seguras desactivadas. Sin cableado adicional en los bloques de terminales de E/S seguras (X31 y X32), la función STO está siempre activa y el motor no gira. Para obtener más información, consulte la _Guía de funcionamiento - Seguridad funcional de iC7-Aqua e iC7-HVACR_ (136R0448).

- Para desactivar la función STO, instale cables de puente en los terminales X31 y X32. Consulte el paso 8 de la sección _Ilustraciones_ .

- Para utilizar la función STO, conecte un dispositivo de seguridad a uno o ambos bloques de terminales de E/S seguras. Consulte el paso 1 de la sección _Ilustraciones_ . Para evitar fallos o avisos erróneos, los bloques de terminales de I/O seguras que no se utilicen deben desactivarse utilizando cables de puente o una pinza de puente. En la bolsa de accesorios se incluye una pinza de puente.

**ADVERTENCIA**

#### ROTACIÓN RESIDUAL

La función STO se puede utilizar para cualquier tipo de motor. Pueden producirse 2 fallos en el semiconductor de potencia del convertidor. Los fallos pueden provocar una rotación residual. La rotación puede calcularse así: ángulo=360/(número de pares de polos).

- Asegúrese de que esta rotación residual no suponga un riesgo para la seguridad. Esta situación no es relevante para los motores de inducción.

### AVISO

Tras la instalación inicial, y tras cada cambio que se efectúe en la instalación o aplicación, es necesario llevar a cabo una prueba de puesta en marcha correcta de la función STO.

#### Prueba de puesta en servicio

Existen dos tipos de pruebas de puesta en servicio basadas en si el parámetro de STO se ha configurado para rearranque manual (M) o automático (A). Para obtener más información sobre el parámetro STO, consulte la guía de aplicación.

- Si el _parámetro 7.3.1 Respuesta de Safe Torque Off_ = _Fallo, restablecimiento necesario_ , ejecute los pasos señalados con una "M".

- Si el _parámetro 7.3.1 Respuesta de Safe Torque Off_ = _Advertencia, sin restablecimiento necesario_ , ejecute los pasos señalados con una "A".

Tabla **1: Prueba de puesta en servicio para la función STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tipo de prueba</strong></th><th><strong>Pasos de la puesta en servicio</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Conecte la alimentación del convertidor de frecuencia.</td><td></td></tr>
<tr><td>M/A</td><td>Compruebe que no haya ningún fallo de seguridad.</td><td></td></tr>
<tr><td>M/A</td><td>Ponga en marcha el motor.</td><td></td></tr>
<tr><td>M/A</td><td>Sin interrumpir la alimentación de red, retire el suministro de tensión de 24 V CC que llega a los terminales de entrada STO mediante el uso del dispositivo de seguridad.</td><td></td></tr>
<tr><td>M/A</td><td>Compruebe que el motor funcione por inercia. Este proceso puede tardar algo de tiempo.</td><td></td></tr>
<tr><td>M/A</td><td>Asegúrese de que la función STO activada se muestre en el panel de control o en el registro de eventos.</td><td></td></tr>
<tr><td>M/A</td><td>Si se utiliza el feedback de STO, verifique que la función STO está activada comprobando el es-tado del feedback de STO.</td><td></td></tr>
<tr><td>M/A</td><td>Vuelva a aplicar un suministro externo de 24 V CC a los dos terminales de entrada de STO.</td><td></td></tr>
<tr><td>M/–</td><td>Compruebe que el motor permanezca en estado de inercia y que todos los relés conectados per-manezcan activos.</td><td></td></tr>
</table>
</div>

<span id="page-30"></span>

Tabla **1: Prueba de puesta en servicio para la función STO -** (continuación)

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tipo de prueba</strong></th><th><strong>Pasos de la puesta en servicio</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/–</td><td>Envíe una señal de reset a través de fieldbus, I/O digitales o el panel de control.</td><td></td></tr>
<tr><td>M/A</td><td>Verifique que el motor arranque y funcione dentro del rango de velocidad original.</td><td></td></tr>
</table>
</div>

## 1.7 Pérdidas de potencia y eciencia

Para conocer los datos de pérdida de potencia, incluidas las pérdidas a carga parcial, consulte <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>
