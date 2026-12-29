# 1 Instalación

## 1.1 Concienciación sobre la seguridad y la instalación

Con el convertidor de frecuencia se incluyen una guía de instalación rápida y una guía de seguridad. Antes de comenzar la instalación, lea todas las directrices y precauciones de seguridad de la guía de seguridad (136R0243). Para obtener más información sobre la ciberseguridad, consulte el apartado Funciones de seguridad en la guía de aplicación (136R0283). La guía de diseño y la guía de aplicación [se pueden descargar en https://www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)

## 1.2 Herramientas necesarias

- Elemento de elevación

- Cinta métrica

- Llave con alargaderas y vasos de 8, 17 y 19 mm

- Destornilladores Torx y ranurados (T25, SL1 y SL2)

- Engastador de cables

- Punzón de chapa metálica o tenazas para la placa de entrada de cables

## 1.3 Verificación del envío y del contenido

Asegúrese de que los elementos suministrados y la información de las etiquetas de los productos se correspondan con la confirmación del pedido. La etiqueta del producto se encuentra en la parte superior del convertidor.

![](_img/p0023-15.png){width=387px}

![](_img/p0023-16.png){width=415px}

![](_img/p0023-17.png){width=8px}

**Figura 1: Ejemplo de una etiqueta de producto**

- **1** Código de modelo (el código 2D muestra el código de **2** Código numérico, número de serie y fecha de fabricación modelo completo) (YYWW)

- **3** Potencia nominal **4** Tensión de entrada y salida, frecuencia e intensidad **5** Tipo de bastidor **6** Código de conformidad

- **7** Código 2D: accesible mediante un lector de códigos de barras compatible con Datamatrix ECC 200, que contiene el código de modelo, el número de serie, el número de pieza y la fecha de fabricación.

<span id="page-24"></span>

## 1.4 Instalación conforme a EMC

Para una instalación conforme a EMC, consulte la guía de diseño o funcionamiento y siga las instrucciones para la instalación eléctrica.

- Utilice cables apantallados para la salida del motor (se aceptan cables no apantallados en conductos de metal), el freno, la CC y el cableado de control.

- Conecte la pantalla a las protecciones en ambos extremos. Si los puntos de conexión de la pantalla tienen una diferencia de potencial de tensión, conecte un cable ecualizador de baja impedancia en paralelo al cable apantallado. De lo contrario, interrumpa la conexión de la pantalla en un extremo para evitar lazos de corriente a tierra.

- Asegúrese de que los cables del motor, el freno y la CC sean lo más cortos posible para reducir el nivel de interferencias de todo el sistema.

- Si fuera posible, deje un espacio libre mínimo de 200 mm (7,9 in) entre los cables de entrada de alimentación, de motor y de control.

- Devuelva las corrientes a la unidad mediante el uso de una placa EMC. Asegúrese de que la placa EMC y el chasis del convertidor de frecuencia hagan buen contacto eléctrico a través de los tornillos de montaje.

- Las piezas identificadas con ( ! ) deben estar instaladas. Consulte el paso 4 de la sección Ilustraciones.

## 1.5 Instalación del convertidor

**ADVERTENCIA**

#### RIESGO DE DESCARGA

Tocar un terminal o un enchufe de conexión de CC, red o motor no cubiertos puede provocar lesiones graves o incluso la muerte.

- Todas las cubiertas de protección de los conectores y terminales del motor, la alimentación de red y las conexiones de DC deben instalarse dentro de un alojamiento IP20 para así obtener una clasificación de protección IP20. Si las cubiertas de los conectores y terminales no están instaladas, la clasificación de protección se considera IP00.

La ubicación de la instalación es importante. La intensidad de salida máxima está disponible cuando se cumplen las siguientes condiciones de instalación. Para temperaturas y altitudes fuera de estos intervalos, consulte los apartados dedicados a la Reducción de potencia en la Guía de diseño.

- Temperatura máxima del aire circundante: 45 ºC (113 ºF) de media durante un periodo de 24 horas y 50 ºC (122 ºF) para un periodo de una hora.

- Temperatura mínima del aire circundante: –30 °C (–22 °F).

- Altitud <1000 m (3280 pies) sobre el nivel del mar.

   **1.** Identificación del tipo de bastidor. Consulte **<u>Figura</u>** <u>1.</u>

   **2.** Asegúrese de que el entorno de funcionamiento y la instalación eléctrica cumplan con las siguientes normas.

      - **a.** Grado 2 de contaminación/sin acondicionamiento en interiores.

      - **b.** Categoría de sobretensión 3.

   **3.** Revise el diagrama de cableado. Consulte la ilustración del paso 1.

Todos los cableados deben cumplir las normas nacionales y locales sobre requisitos de sección transversal y temperatura ambiente. Las conexiones flojas pueden provocar fallos o una reducción del rendimiento en el equipo. Apriete los terminales de acuerdo con el valor de par de apriete correcto que se muestra en la ilustración del paso 8.

**4.** Revise las especificaciones de los fusibles. Véase la ilustración del paso 2.

El convertidor puede ser adecuado para su uso en un circuito capaz de proporcionar una intensidad nominal de cortocircuito (SCCR) máxima de 100 kA al valor nominal de tensión correspondiente del convertidor de frecuencia. Para

<span id="page-25"></span>

conocer las clasificaciones SCCR del magnetotérmico/controlador del motor combinado y el interruptor de desconexión de la red eléctrica, consulte la Guía de diseño.

**5.** Revise las especificaciones del cable de alimentación. Consulte la ilustración del paso 3.

Utilice un cable de cobre con una clasificación mínima de 70 ° C (158 ° F) para las protecciones Fx02-Fx07 y una clasificación de 90 ° C (194 ° F) para las protecciones Fx08. Para el cable de aluminio, consulte la guía de diseño.

**6.** Instale el convertidor de frecuencia siguiendo los pasos numerados en la sección Ilustraciones. Ciertas ilustraciones/pasos hacen referencia a un tipo de bastidor determinado y se identifican como tales. Si la ilustración o el paso son válidos para todas las versiones, el segundo carácter de la designación de bastidor se sustituye por una x; por ejemplo, Fx06 indica FA06, FB06 y FK06.

   - **a.** Acople los componentes de la bolsa de accesorios al convertidor (ilustración del paso 4).

   - **b.** Monte el convertidor sobre o contra una superficie de montaje sólida y no combustible, como por ejemplo una superficie de hormigón o metal. Asegúrese de que la refrigeración sea adecuada dejando un espacio mínimo por encima y por debajo del convertidor (ilustración del paso 5).

   - **c.** Para los bastidores FK06-FK08, taladre orificios para cables en la placa de entrada de cables e instale los prensacables (ilustración del paso 6).

   - **d.** Instale el cableado de control (ilustración del paso 7).

   - **e.** Instale el cableado del motor, de alimentación de red y de conexión a tierra (ilustración del paso 8).

   - **f.** Tienda los cables de control hacia el lateral del convertidor (ilustración del paso 9).

**7.** Fije firmemente la cubierta al convertidor.

**8.** Realice el primer accionamiento y ajuste el motor. Consulte la Guía de aplicación para la industria de la serie iC7.

**9.** Configure el bus de campo. Consulte la Guía de aplicación del bus de campo de la serie iC7.

## 1.6 Seguridad funcional (Safe Torque Off)

El convertidor se envía con todas las entradas seguras desactivadas. Sin cableado adicional en los bloques de terminales de E/S seguras (X31 y X32), la función STO está siempre activa y el motor no gira. Para obtener más información, consulte la Guía de funcionamiento de seguridad funcional de la serie iC7 (136R0268).

- Para deshabilitar la función STO, instale cables de puente en los terminales X31 y X32. Consulte el paso 7.

- Para utilizar la función STO, conecte un dispositivo de seguridad a uno o ambos bloques de terminales de E/S seguras. Consulte el paso 1. Para evitar fallos o avisos erróneos, los bloques de terminales de E/S seguras que no se utilicen deben desactivarse utilizando cables de puente o una pinza de puente. En la bolsa de accesorios se incluye una pinza de puente.

**ADVERTENCIA**

#### ROTACIÓN RESIDUAL

La función STO puede utilizarse con motores síncronos, asíncronos y de magnetización permanente. Pueden producirse dos fallos en el semiconductor de potencia del convertidor de frecuencia. Los fallos pueden provocar una rotación residual si se utilizan motores síncronos o de magnetización permanente. La rotación puede calcularse así: ángulo=360/(número de polos). La aplicación que usa motores síncronos o de magnetización permanente debe tener en cuenta esta rotación residual y garantizar que no suponga ningún riesgo para la seguridad. Esta situación no es relevante para los motores asíncronos.

### AVISO

Tras la instalación inicial, y tras cada cambio que se efectúe en la instalación o aplicación, es necesario llevar a cabo una prueba de puesta en marcha correcta de la función STO.

<span id="page-26"></span>

### Prueba de puesta en servicio

Existen dos tipos de pruebas de puesta en servicio basadas en si el parámetro de STO se ha configurado para rearranque manual (M) o automático (A). Para obtener más información sobre el parámetro STO, consulte la guía de aplicación.

- Si el _parámetro 7.2.1 Respuesta de Safe Torque Off_ = _Fallo, restablecimiento necesario_ , ejecute los pasos señalados con una «M».

- Si el _parámetro 7.2.1 Respuesta de Safe Torque Off_ = _Advertencia, sin restablecimiento necesario_ , ejecute los pasos señalados con una «A».

**Tabla 1: Prueba de puesta en servicio para la función STO**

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
<tr><td>M/–</td><td>Compruebe que el motor permanezca en estado de inercia y que todos los relés conectados permanezcan activos.</td><td></td></tr>
<tr><td>M/–</td><td>Envíe una señal de reset a través de fieldbus, I/O digitales o el panel de control.</td><td></td></tr>
<tr><td>M/A</td><td>Verifique que el motor arranque y funcione dentro del rango de velocidad original.</td><td></td></tr>
</table>
</div>

## 1.7 Pérdidas de potencia y eficiencia

Para conocer los datos de pérdida de potencia, incluidas las pérdidas a carga parcial, consulte <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>
