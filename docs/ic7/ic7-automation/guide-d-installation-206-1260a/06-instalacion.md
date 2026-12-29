# 1 Instalación

## 1.1 Concienciación sobre la seguridad y la instalación

Con el convertidor de frecuencia se incluyen una guía de instalación rápida y una guía de seguridad. Antes de comenzar la instalación, lea todas las directrices y precauciones de seguridad de la guía de seguridad (136R0243). Para obtener más información sobre la ciberseguridad, consulte el apartado _Funciones de seguridad_ en la guía de aplicación (136R0283). La guía de diseño y la guía de aplicación se pueden descargar en <u>[https://www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Herramientas necesarias

- Elemento de elevación

- Cinta métrica

- Llave con alargaderas y vasos de 8, 17 y 19 mm

- Destornilladores Torx y ranurados (T25, SL1 y SL2)

- Engastador de cables

- Punzón de chapa metálica o tenazas para la placa de entrada de cables

## 1.3 Vericación del envío y del contenido

Asegúrese de que los elementos suministrados y la información de las etiquetas de los productos se correspondan con la confirmación del pedido. La etiqueta del producto se encuentra en el ángulo inferior derecho de la puerta exterior y también en el interior del convertidor.

![](_img/p0023-14.png){width=682px}

Figura **1: Ejemplo de una etiqueta de producto**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Código de modelo (el código 2D muestra el código de modelo completo)</td><td>2</td><td>Código numérico (P/N) y número de serie (S/N)</td></tr>
<tr><td>3</td><td>Potencia nominal</td><td>4</td><td>Tensión de entrada y salida, frecuencia e intensidad</td></tr>
</table>
</div>

<span id="page-24"></span>

- 5 Fecha de fabricación (AASS) 6 Código 2D: accesible mediante un lector de códigos de barras compatible con Datamatrix ECC 200, que contiene el código de modelo, el número de serie, el número de pieza y la fecha de fabricación.

- 7 Tipo de bastidor 8 Código de conformidad

## 1.4 Instalación conforme a EMC

Para una instalación conforme a EMC, consulte la guía de diseño o funcionamiento y siga las instrucciones para la instalación eléctrica.

- Utilice cables apantallados para el motor (se aceptan cables no apantallados en conductos de metal) y el cableado de control.

- Conecte la pantalla a las protecciones en ambos extremos. Si los puntos de conexión de la pantalla tienen una diferencia de potencial de tensión, conecte un cable ecualizador de baja impedancia en paralelo al cable apantallado. De lo contrario, interrumpa la conexión de la pantalla en el extremo 1 para evitar lazos de corriente a tierra.

- Asegúrese de que los cables del motor sean lo más cortos posible para reducir el nivel de interferencias de todo el sistema.

- Deje un espacio libre mínimo de 200 mm (7,9 in) entre los cables de entrada de alimentación, del motor y de control.

- Devuelva las corrientes a la unidad mediante una placa de montaje metálica. Asegúrese de que la placa de montaje y el chasis del convertidor de frecuencia hagan buen contacto eléctrico a través de los tornillos de montaje.

## 1.5 Instalación del convertidor

**ADVERTENCIA**

#### RIESGO DE DESCARGA

Tocar un terminal o un enchufe de conexión de CC, red o motor no cubiertos puede provocar lesiones graves o incluso la muerte.

- Todas las cubiertas de protección de los conectores y terminales del motor, la alimentación de red y las conexiones de DC deben instalarse dentro de un alojamiento IP20 para así obtener una clasificación de protección IP20. Si las cubiertas de los conectores y terminales no están instaladas, la clasificación de protección se considera IP00.

La ubicación de la instalación es importante. La intensidad de salida máxima está disponible cuando se cumplen las siguientes condiciones de instalación. Para temperaturas y altitudes fuera de estos intervalos, consulte los apartados dedicados a la _Reducción de potencia_ en la Guía de diseño.

- Temperatura ambiente máxima del aire para un funcionamiento con sobrecarga elevada: 45 ºC (113 ºF) de media durante un periodo de 24 horas y 50 ºC (122 ºF) para un periodo de una hora. Para una sobrecarga baja, temperatura ambiente máxima del aire: 40 ºC (104 ºF) de media durante un periodo de 24 horas y 45 ºC (113 ºF) para un periodo de 1 hora.

- Temperatura ambiente mínima del aire: –30 °C (–22 °F).

- Altitud <1000 m (3280 pies) sobre el nivel del mar.

   1. Identificación del tipo de bastidor. Consulte <u>Figura 1.</u>

   2. Asegúrese de que el entorno de funcionamiento y la instalación eléctrica cumplan con las siguientes normas.

      - a. Grado 2 de contaminación/sin acondicionamiento en interiores.

      - b. Categoría de sobretensión 3.

   3. Revise el diagrama de cableado. Consulte la ilustración del paso 1.

<span id="page-25"></span>

Todos los cableados deben cumplir las normas nacionales y locales sobre requisitos de sección transversal y temperatura ambiente. Las conexiones flojas pueden provocar fallos o una reducción del rendimiento en el equipo. Apriete los terminales de acuerdo con el valor de par de apriete correcto que se muestra en la ilustración del paso 8.

4. Revise las especificaciones de los fusibles. Véase la ilustración del paso 2.

El convertidor puede ser adecuado para su uso en un circuito capaz de proporcionar una intensidad nominal de cortocircuito (SCCR) máxima de 100 kA al valor nominal de tensión correspondiente del convertidor de frecuencia. Para conocer los valores nominales de SCCR del interruptor de desconexión de la red, consulte la guía de diseño.

5. Revise las especificaciones del cable de alimentación. Consulte la ilustración del paso 3.

Utilice cable de cobre para una temperatura nominal mínima de 70 °C (158 °F). Para el cable de aluminio, consulte la guía de diseño.

6. Instale el convertidor de frecuencia siguiendo los pasos numerados en la sección _Ilustraciones_ . Ciertas ilustraciones/pasos hacen referencia a un tipo de bastidor determinado y se identifican como tales. Si la ilustración o el paso son válidos para todas las versiones, el segundo carácter de la designación de bastidor se sustituye por una x. Por ejemplo, Fx09 indica FA09, FB09a, FB09c, FK09a y FK09c. En los casos en los que se utilizan los tipos de bastidor FK09 o FK10, la ilustración/paso incluye tanto la versión de altura estándar (a) como la de altura extendida (c).

   - a. Acople los componentes de la bolsa de accesorios al convertidor (ilustración del paso 4).

   - b. Monte el convertidor sobre o contra una superficie de montaje sólida y no combustible como, por ejemplo, una superficie de hormigón o metal (ilustración del paso 5). Si está configurado con la opción de panel de acceso al disipador, deje espacio libre para el panel de acceso.

FK09a/FB09a, FK09c/FB09c y FK10a/FB10a pueden instalarse en pie si se instalan con el kit de pedestal opcional.

   - c. Asegúrese de que la refrigeración sea adecuada dejando el espacio libre necesario alrededor del convertidor. Las instalaciones de montaje en pared requieren 225 mm (8,9 in) de espacio superior e inferior, mientras que las instalaciones de montaje en el suelo solo requieren 225 mm (8,9 in) de espacio superior.

   - d. Cree las aberturas en la placa de entrada de cables (ilustración del paso 6).

   - e. Identifique los terminales para extensiones de funciones, fieldbus, potencia y conexión a tierra (ilustración del paso 7).

   - f. Instale el cableado de control (ilustración del paso 8).

   - g. Instale el cableado del motor, de la alimentación de red y de la conexión a tierra (ilustración del paso 9).

   - h. Tienda los cables de control (ilustración del paso 10).

7. Fije firmemente la cubierta al convertidor.

8. Realice el primer accionamiento y ajuste el motor. Consulte la _Guía de aplicación para la industria de la serie iC7_ .

9. Configure el fieldbus. Consulte la _Guía de aplicación del bus de campo de la serie iC7_ .

## 1.6 Seguridad funcional (Safe Torque Off)

El convertidor se envía con todas las entradas seguras desactivadas. Sin cableado adicional en los bloques de terminales de E/S seguras (X31 y X32), la función STO está siempre activa y el motor no gira. Para obtener más información, consulte la _Guía de funcionamiento de seguridad funcional de la serie iC7_ (136R0268).

- Para deshabilitar la función STO, instale cables de puente en los terminales X31 y X32. Consulte el paso 7.

- Para utilizar la función STO, conecte un dispositivo de seguridad a uno o ambos bloques de terminales de E/S seguras. Consulte el paso 1. Para evitar fallos o avisos erróneos, los bloques de terminales de E/S seguras que no se utilicen deben desactivarse utilizando cables de puente o una pinza de puente. En la bolsa de accesorios se incluye una pinza de puente.

<span id="page-26"></span>

**ADVERTENCIA**

#### ROTACIÓN RESIDUAL

La función STO puede utilizarse con motores síncronos, asíncronos y de magnetización permanente. Pueden producirse dos fallos en el semiconductor de potencia del convertidor de frecuencia. Los fallos pueden provocar una rotación residual si se utilizan motores síncronos o de magnetización permanente. La rotación puede calcularse así: ángulo=360/(número de polos). La aplicación que usa motores síncronos o de magnetización permanente debe tener en cuenta esta rotación residual y garantizar que no suponga ningún riesgo para la seguridad. Esta situación no es relevante para los motores asíncronos.

### AVISO

Tras la instalación inicial, y tras cada cambio que se efectúe en la instalación o aplicación, es necesario llevar a cabo una prueba de puesta en marcha correcta de la función STO.

#### Prueba de puesta en servicio

Existen dos tipos de pruebas de puesta en servicio basadas en si el parámetro de STO se ha configurado para rearranque manual (M) o automático (A). Para obtener más información sobre el parámetro STO, consulte la guía de aplicación.

- Si el _parámetro 7.2.1 Respuesta de Safe Torque Off_ = _Fallo, restablecimiento necesario_ , ejecute los pasos señalados con una «M».

- Si el _parámetro 7.2.1 Respuesta de Safe Torque Off_ = _Advertencia, sin restablecimiento necesario_ , ejecute los pasos señalados con una «A».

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
<tr><td>M/–</td><td>Envíe una señal de reset a través de fieldbus, I/O digitales o el panel de control.</td><td></td></tr>
<tr><td>M/A</td><td>Verifique que el motor arranque y funcione dentro del rango de velocidad original.</td><td></td></tr>
</table>
</div>

## 1.7 Pérdidas de potencia y eciencia

Para conocer los datos de pérdida de potencia, incluidas las pérdidas a carga parcial, consulte <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>
