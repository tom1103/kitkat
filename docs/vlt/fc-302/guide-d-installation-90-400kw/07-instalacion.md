# 1 Instalación

## 1.1 Concienciación sobre la seguridad y la instalación

Antes de instalar el convertidor de frecuencia, lea todas las directrices y precauciones de seguridad de esta guía de instalación. Es posible acceder a documentación adicional, como la guía de diseño y la guía de programación específicas del producto, así como a las guías de seguridad funcional, escaneando el código QR que aparece en la portada. Las herramientas para PC y la calculadora de rendimiento MyDrive® Energy se pueden descargar en <u>[www.danfoss.com.](https://www.danfoss.com/en/products/dds/low-voltage-drives/)</u>

## 1.2 Resumen de la seguridad

Para instalar el producto de forma segura:

- Compruebe que el contenido de la entrega sea correcto y que esté completo.

- Nunca instale ni ponga en marcha unidades dañadas. Si hay signos de daños, póngase en contacto inmediatamente con la empresa de transporte para presentar una reclamación.

- Siga las instrucciones de esta guía y de las guías específicas de los productos.

- Asegúrese de que todo el personal que trabaje con el producto haya leído y comprendido esta guía y cualquier otra guía de producto adicional. Póngase en contacto con Danfoss si la información proporcionada no es clara o falta información.

## 1.3 Grupo objetivo y cualicaciones necesarias

Se precisan un transporte, un almacenamiento, una instalación, un funcionamiento y un mantenimiento correctos y fiables para que los productos funcionen de un modo seguro y sin ningún tipo de problemas. Solo el personal cualificado puede realizar todas las actividades relacionadas con estas tareas. El personal cualificado corresponde al técnico debidamente formado que está familiarizado y autorizado para la realización de la instalación, la puesta en marcha y el mantenimiento de equipos/sistemas y circuitos conforme a la legislación y la normativa vigentes. Asimismo, el personal cualificado debe estar familiarizado con las instrucciones y medidas de seguridad descritas en esta guía y en otras guías relevantes. Los electricistas no cualificados no deben llevar a cabo ninguna instalación eléctrica ni ninguna tarea de resolución de problemas.

Se requiere formación especializada para la reparación. Solo el personal cualificado y autorizado de Danfoss puede reparar este equipo.

## 1.4 Símbolos de seguridad

En esta guía se han utilizado los siguientes símbolos:

### PELIGRO

Indica situaciones peligrosas que, si no se evitan, producirán lesiones graves e incluso la muerte.

**ADVERTENCIA**

Indica situaciones peligrosas que, de no evitarse, pueden dar lugar a lesiones graves e incluso la muerte.

### PRECAUCIÓN

Indica situaciones peligrosas que, de no evitarse, pueden dar lugar a lesiones leves o moderadas.

### AVISO

Indica información importante pero no relativa a peligros (por ejemplo, mensajes relacionados con daños materiales).

<span id="page-50"></span>

## 1.5 Medidas de seguridad

**ADVERTENCIA**

#### FALTA DE PRECAUCIÓN RESPECTO A LAS CUESTIONES DE SEGURIDAD

Antes de comenzar con la instalación, lea todas las directrices y precauciones de seguridad de esta guía de instalación. Es posible acceder a documentación adicional, como la guía de funcionamiento, la guía de diseño y la guía de programación específicas del producto, así como a las guías de seguridad funcional, escaneando el código QR que aparece en la portada. Las herramientas para PC y MyDrive® Energy se pueden descargar en www.danfoss.com.

Esta guía ofrece información importante sobre cómo evitar lesiones y daños a los equipos o al sistema. Si no se tiene en cuenta esta información, podrían producirse importantes desperfectos en los equipos, lesiones graves o incluso muertes.

l Asegúrese de comprender plenamente los peligros y las medidas de seguridad presentes en la aplicación.

- Antes de realizar cualquier trabajo eléctrico en el convertidor, bloquee y etiquete todas las fuentes de alimentación del convertidor.

**ADVERTENCIA**

#### ELEVACIÓN DE CARGAS PESADAS

El convertidor puede ser pesado. Elevar objetos pesados de forma incorrecta puede provocar la muerte, lesiones personales o daños materiales.

- Siga las normas de seguridad locales sobre elevación.

- Compruebe el peso del convertidor. El peso se indica en la parte exterior de la caja de envío.

- Si se utiliza un equipo de elevación, asegúrese de que esté en buenas condiciones de funcionamiento y que pueda levantar el peso del convertidor de frecuencia de forma segura.

- Pruebe a elevar el convertidor para verificar si el centro de gravedad es el adecuado. Si no está nivelado, vuelva a determinar el punto de elevación.

**ADVERTENCIA**

#### TENSIÓN PELIGROSA

Los convertidores tienen una tensión peligrosa cuando están conectados a la red de CA o CC. Si la instalación, el arranque y el mantenimiento no son efectuados por personal cualificado, pueden causarse lesiones graves o incluso la muerte.

- Únicamente el personal cualificado deberá realizar la instalación, la puesta en marcha y el mantenimiento.

<span id="page-51"></span>

**ADVERTENCIA**

#### TIEMPO DE DESCARGA

El convertidor contiene condensadores en el bus de CC que podrán seguir energizados aunque el convertidor esté apagado. Puede haber tensión alta presente aunque las luces indicadoras de aviso estén apagadas. Si, después de desconectar la alimentación, no espera el tiempo especificado antes de realizar cualquier trabajo de reparación o tarea de mantenimiento, pueden producirse lesiones graves o incluso la muerte.

- Parada del motor

- Desconecte todas las fuentes de alimentación, incluidos los motores de magnetización permanente.

- Espere a que los condensadores se descarguen por completo. El tiempo de descarga se especifica en el convertidor.

- Verifique la descarga completa midiendo los niveles de tensión de red de entrada CA y del bus de CC

**ADVERTENCIA**

#### ARRANQUE ACCIDENTAL

Cuando el convertidor de frecuencia se conecta a la red de CA o a los terminales de CC, el motor puede arrancar en cualquier momento, lo que generaría el riesgo de sufrir lesiones graves o incluso la muerte, así como daños al equipo u otros objetos.

- Detenga el convertidor y el motor antes de configurar los parámetros.

- Asegúrese de que el convertidor de frecuencia no pueda arrancarse mediante un conmutador externo, una orden de bus de campo, una señal de referencia de entrada desde el panel de control o por la eliminación de un estado de fallo.

- Desconecte el convertidor de la red de alimentación siempre que las consideraciones de seguridad lo requieran, para evitar un arranque accidental del motor.

- Compruebe que el convertidor, el motor y cualquier equipo accionado estén listos para funcionar.

**ADVERTENCIA**

#### RIESGO DE DESCARGA ELÉCTRICA E INCENDIO

El convertidor puede provocar una intensidad de CC en el conductor de tierra en una red de distribución flotante/sin conexión a tierra cuando una fase queda derivada a esta. Si no se utiliza un dispositivo de protección de intensidad residual (RCD) de tipo B, pueden producirse descargas eléctricas o incendios.

- Utilice un dispositivo de protección de corriente residual (RCD) de tipo B en el lado de la fuente de alimentación.

**ADVERTENCIA**

#### TENSIÓN INDUCIDA

La tensión inducida desde los cables de salida a motor que puedan estar próximos a los cables de potencia de entrada, pueden cargar los condensadores del equipo, incluso si la alimentación de red está apagada y bloqueada. La colocación de los cables de salida de motor separados, no agrupados entre si, y la no utilización de cables apantallados, puede provocar la muerte o daños físicos importantes.

- Instale los cables de salida de motor en conductos independientes o utilice cables apantallados.

- Bloquee/etiquete todos los convertidores de frecuencia de forma simultánea.

<span id="page-52"></span>

**ADVERTENCIA**

#### RIESGO DE DESCARGA ELÉCTRICA

Debido a las capacidades parásitas del cable de motor apantallado, las corrientes de fuga sobrepasan los 3,5 mA. No realizar una toma de tierra adecuada del convertidor de frecuencia puede provocar lesiones graves e incluso la muerte.

- Asegúrese de que el tamaño mínimo del conductor de tierra cumpla con las normas de seguridad locales para equipos con una alta corriente de contacto.

- Utilice un conductor de tierra reforzado según IEC 60364-5-54 cl. 543.7 o las normas de seguridad locales para equipos con corriente de fuga >3,5 mA.

- Para conexión a tierra reforzada:

Utilice un conductor de tierra con una sección transversal de al menos 10 mm<sup>2</sup> (8 AWG) Cu o 16 mm<sup>2</sup> (6 AWG) Al, o un conductor de tierra adicional con la misma área de sección transversal que el conductor de tierra original, según se especifica en la norma IEC 60364-5-54, con una área transversal mínima de 2,5 mm<sup>2</sup> (14 AWG) con protección mecánica o 4 mm<sup>2</sup> (12 AWG) sin protección mecánica.

Utilice un conductor de tierra dentro de una protección o bien protéjalo a lo largo de todo su recorrido para evitar daños mecánicos.

Utilice un conductor de tierra que forme parte de un cable de alimentación multiconductor con una sección transversal mínima de cable PE de 2,5 mm<sup>2</sup> (14 AWG) que se conecte de forma fija o se enchufe mediante un conector industrial. El cable de alimentación multiconductor debe instalarse con un protector contra tirones adecuado.

**ADVERTENCIA**

#### PELIGRO DE FALLO INTERNO

Si el convertidor de frecuencia no está correctamente cerrado, un fallo interno en el mismo puede causar lesiones graves.

- Asegúrese de que todas las cubiertas de seguridad estén colocadas y fijadas de forma segura antes de suministrar electricidad.

### PRECAUCIÓN

#### AISLAMIENTO DEL TERMISTOR

Riesgo de lesiones personales o daños al equipo.

l Para cumplir los requisitos de aislamiento PELV, utilice únicamente termistores con aislamiento reforzado o doble.

### AVISO

#### CONEXIÓN EN TRIÁNGULO CON TOMA A TIERRA

El convertidor no está diseñado para funcionar en una red en triángulo con conexión a tierra sin una fase de red

<span id="page-53"></span>

### AVISO

#### EXCESO DE CALOR Y DAÑOS MATERIALES

La sobreintensidad puede generar un exceso de calor en el interior del convertidor. Si no se proporciona una protección de sobreintensidad, podría producirse riesgo de incendio y daños materiales.

- Utilice dispositivos de protección adicionales, tales como fusibles, protecciones contra sobrecarga del motor o un protector de circuito de motor (MCP), entre el convertidor y el motor para aplicaciones con varios motores.

- Se requieren dispositivos de protección para proporcionar protección contra cortocircuitos y sobreintensidades. Si los fusibles y los magnetotérmicos no se suministran de fábrica, el instalador deberá proporcionarlos. Consulte la guía de diseño para obtener más información.

### AVISO

#### DAÑOS EN EL MOTOR

La protección contra sobrecargas en el motor no está activada por defecto. Si no se habilita la función de protección ETR, no se dispondrá de la protección de sobrecarga del motor y podrían producirse daños en el motor si este se sobrecalienta.

- Para proporcionar protección de sobrecarga del motor de clase 20, active la función ETR. Para obtener más información, consulte la Guía de programación.

## 1.6 Herramientas necesarias

- Elemento de elevación

- Metro

- Taladro con diferentes brocas

- Destornilladores (Torx, Phillips, ranurados)

- Llave de tubo con adaptadores de 7–17 mm

- Extensiones de llaves

- Punzón y/o alicates para chapa metálica

- Engastador de cables

## 1.7 Vericación del envío y del contenido

Compruebe que los elementos suministrados y la información de la etiqueta del producto coincidan con el pedido. La etiqueta del producto se encuentra en la parte externa del convertidor. Utilice un lector de códigos de barras compatible con Data Matrix ECC 200 para obtener el código de modelo, el código numérico, el número de serie y la fecha de fabricación del código 2D en la etiqueta del producto.

<span id="page-54"></span>

![](_img/p0054-02.png){width=683px}

Figura **1: Ejemplo de una etiqueta de producto**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Código tipo</td><td>2</td><td>Referencia y número de serie</td></tr>
<tr><td>3</td><td>Potencia nominal</td><td>4</td><td>Intensidad, frecuencia y tensión de entrada/salida</td></tr>
<tr><td>5</td><td>Grado de protección de las protecciones</td><td>6</td><td>Tamaño del alojamiento</td></tr>
<tr><td>7</td><td>Código 2D</td><td>8</td><td>Etiqueta de producto con el tiempo de descarga</td></tr>
</table>
</div>

## 1.8 Instalación conforme a EMC

Si desea más información, consulte la guía de funcionamiento o la guía de diseño.

- Utilice cables apantallados para la salida del motor (se aceptan cables no apantallados en conductos de metal), el freno, la CC y el cableado de control.

- Asegúrese de que los cables del motor, el freno y la DC sean lo más cortos posible para reducir el nivel de interferencias de todo el sistema. Deje un espacio libre mínimo de 200 mm (7,9 in) entre los cables de entrada de alimentación, del motor y de control.

- Utilice unas abrazaderas de conexión EMC adecuadas para garantizar un buen contacto eléctrico entre la placa de montaje y el bastidor metálico del armario a través de los tornillos de montaje.

- Si los puntos de conexión de la pantalla tienen una diferencia de potencial de tensión, conecte un cable ecualizador de baja impedancia en paralelo al cable apantallado.

- Al usar relés, cables de control, interfaz de señales, bus de campo o freno, conecte la pantalla a la protección por ambos lados. Si la conexión a tierra tiene una alta impedancia, es sensible al ruido, o tiene una componente de corriente, interrumpa la conexión de la pantalla en un extremo para del cable evitar lazos de corriente a tierra.

## 1.9 Instalación del convertidor

<span id="page-55"></span>

**ADVERTENCIA**

#### RIESGO DE DESCARGA

Tocar un terminal o un enchufe de conexión de CC, red o motor no cubiertos puede provocar lesiones graves o incluso la muerte.

- Todas las cubiertas de protección de los conectores y terminales del motor, la alimentación de red y las conexiones de DC deben instalarse dentro de un alojamiento IP20 para así obtener una clasificación de protección IP20. Si las cubiertas de los conectores y terminales no están instaladas, la clasificación de protección se considera IP00.

**La ubicación de la instalación es importante.** La intensidad de salida máxima está disponible cuando se cumplen las siguientes condiciones de instalación. Para temperaturas y altitudes fuera de estos intervalos, consulte los apartados dedicados a la Reducción de potencia en la guía de diseño específica del producto.

- Temperatura ambiente máxima: 45<sup>º</sup> C (113<sup>º</sup> F) de media durante un periodo de 24 horas y 50<sup>º</sup> C (122<sup>º</sup> F) para un periodo de una hora.

- Temperatura ambiente mínima: 0<sup>º</sup> C (32<sup>º</sup> F).

- Altitud <1000 m (3280 pies) sobre el nivel del mar.

   1. Identifique el tamaño de la protección. Consulte Figura <u>1.</u>

   2. Identifique las opciones que necesiten cableado y ajustes adicionales utilizando el código descriptivo. Consulte el paso 1 de la sección Ilustraciones.

Al escanear el código QR de la portada se abre la página de búsqueda de documentación. Utilice el número de opción para buscar la documentación relacionada. Por ejemplo, utilice MCA 120 para buscar la documentación de VLT® PROFINET MCA 120.

3. Asegúrese de que el entorno de funcionamiento y la instalación eléctrica cumplan con las siguientes normas.

   - a. Grado 2 de contaminación/sin acondicionamiento en interiores.

   - b. Categoría de sobretensión 3.

   - c. Humedad relativa: 5%–95% (IEC 721-3-3; clase 3K3 [sin condensación] durante el funcionamiento).

   - d. Los bastidores IP20/UL de tipo abierto están diseñados para su instalación en armarios cerrados

4. Revise el diagrama de cableado. Consulte el paso 2 de la sección Ilustraciones.

Todos los cableados deben cumplir las normas nacionales y locales sobre requisitos de sección transversal y temperatura ambiente. Las conexiones flojas pueden provocar fallos o una reducción del rendimiento en el equipo. Apriete los terminales de acuerdo con el valor de par de apriete correcto que se muestra en el paso 9 de la sección Ilustraciones.

5. Revise las especificaciones del fusible, el seccionador principal y el magnetotérmico. Consulte el paso 3 de la sección Ilustraciones.

El convertidor puede ser adecuado para su uso en un circuito capaz de proporcionar una intensidad nominal de cortocircuito (SCCR) máxima de 100 kA a 480/600 V. Para conocer la clasificación SCCR de magnetotérmicos y conmutadores, consulte la guía de diseño específica del producto.

6. Revise las especificaciones del cable de alimentación. Consulte el paso 4 de la sección Ilustraciones.

Utilice cable de cobre para una temperatura nominal mínima de 70 °C (158 °F). Para cables de aluminio, consulte la guía de diseño específica del producto.

<span id="page-56"></span>

7. Instale el convertidor de frecuencia siguiendo los pasos numerados en la sección Ilustraciones. Algunos pasos e ilustraciones corresponden a un tamaño de alojamiento de protección específico y están identificadas como tales.

   - a. Fije las piezas de la bolsa de accesorios al convertidor. Consulte el paso 5 de la sección Ilustraciones.

   - b. Monte el convertidor sobre o contra una superficie de montaje sólida y no combustible, como por ejemplo una superficie de hormigón o metal. Asegúrese de que la refrigeración sea adecuada dejando un espacio mínimo por encima y por debajo del convertidor. Consulte el paso 6 de la sección Ilustraciones.

D3h-D4h son dispositivos para montaje en pared, D1h-D2h y D5h-D6h son dispositivos para montaje en pared o suelo, y D7h-D8h son dispositivos para montaje en suelo.

   - c. Habilite aberturas para los cables en la placa de entrada. Consulte el paso 7 de la sección Ilustraciones.

   - d. Instale el cableado del motor, de red y de tierra. Consulte el paso 8 de la sección Ilustraciones.

   - e. Instale el cableado de control. Consulte el paso 9 de la sección Ilustraciones.

   - f. Tienda los cables de control hacia el lado izquierdo del convertidor.

8. Fije firmemente la cubierta al convertidor.

9. Realice el primer accionamiento y ajuste el motor. Consulte la guía de programación específica del producto.

Las opciones de seguridad funcional requieren cableado adicional y la configuración de parámetros. Para obtener más información sobre la instalación de la opción de seguridad, consulte la guía de funcionamiento de seguridad funcional específica, como la guía de funcionamiento de Safe Torque Off.

## 1.10 Modo incendio/emergencia

Cuando funciona en modo incendio/emergencia, el convertidor de frecuencia puede programarse para sacrificarse a sí mismo, de modo que las aplicaciones (por ejemplo, la ventilación o las bombas de agua) sigan funcionando el mayor tiempo posible.

Antes de activar el modo incendio/emergencia, asegúrese de que todos los parámetros relevantes para el motor y la aplicación estén configurados correctamente. recomienda hacer funcionar la aplicación desde la velocidad mínima hasta la máxima y, a continuación, detenerla por completo para verificar que funciona correctamente sin activar ninguna advertencia o alarma en el panel de control local. Si no se completa este paso antes de activar el modo incendio/emergencia, la garantía puede quedar anulada. Para obtener más instrucciones sobre la configuración del modo incendio/emergencia, consulte el grupo de parámetros 24-** Application Functions 2 en la guía de programación específica del producto, o póngase en contacto con la oficina local de .

## 1.11 Pérdidas de potencia y eciencia

Para conocer los datos de pérdida de potencia, incluidas las pérdidas a carga parcial, consulte <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>
