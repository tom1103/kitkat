# 1 Instalação

## 1.1 Conscientização sobre segurança e instalação

Antes de instalar o conversor, leia todas as orientações de segurança e precauções contidas neste guia de instalação. Documentação adicional – o guia de design e o guia de programação específicos do produto e os guias de segurança funcional podem ser acessados com a leitura do código QR contido na tampa frontal. Ferramentas de PC e a Calculadora de Eficiência Energética do MyDrive® podem ser baixados em <u>[www.danfoss.com.](https://www.danfoss.com/en/products/dds/low-voltage-drives/)</u>

## 1.2 Visão geral de segurança

Para instalar o produto com segurança:

- Verifique se o conteúdo da entrega está correto e completo.

- Nunca instale ou dê partida em unidades danificadas. Se houver sinais de danos, entre imediatamente em contato com a empresa de transporte para apresentar uma reclamação.

- Siga as instruções neste guia e nos guias específicos do produto.

- Certifique-se de que todas as pessoas trabalhando com o produto tenham lido e compreendido este guia e todos os guias adicionais do produto. Entre em contato com a Danfoss se as informações fornecidas não estiverem claras ou estiverem faltando.

## 1.3 Grupo-alvo e qualicações necessárias

Para uma operação segura e sem problemas dos produtos, são necessários transporte, armazenamento, instalação, operação e manutenção corretos e confiáveis. Apenas pessoal qualificado tem permissão para realizar atividades relacionadas a essas tarefas. Entende-se por pessoal qualificado profissionais devidamente treinados, familiarizados e autorizados a instalar, colocar em operação e realizar a manutenção dos equipamentos/sistemas e circuitos em conformidade com as leis e regulamentações aplicáveis. Além disso, o pessoal qualificado precisa estar familiarizado com as instruções e as medidas de segurança descritas neste guia e outros guias relevantes. Eletricistas não qualificados não têm permissão para realizar quaisquer atividades de instalação elétrica e de resolução de problemas.

É necessário treinamento especializado para reparos. Somente pessoal qualificado e autorizado Danfoss tem permissão para reparar esse equipamento.

## 1.4 Símbolos de Segurança

Os seguintes símbolos são usados neste guia:

### PERIGO

Indica uma situação perigosa que, se não for prevenida, resultará em morte ou ferimentos graves.

### ADVERTÊNCIA

Indica uma situação perigosa que, se não for prevenida, poderá resultar em morte ou ferimentos graves.

### CUIDADO

Indica uma situação perigosa que, se não for prevenida, poderá resultar em ferimentos leves ou moderados.

### AVISO

Indica informações consideradas importantes, mas não relacionadas a riscos (por exemplo, mensagens relacionadas a danos materiais).

<span id="page-65"></span>

## 1.5 Precauções de Segurança

### ADVERTÊNCIA

#### FALTA DE CONSCIENTIZAÇÃO SOBRE SEGURANÇA

Antes de iniciar a instalação, leia todas as orientações de segurança e precauções contidas neste guia de instalação. Documentação adicional, como o guia de operação, o guia de design e o guia de programação específicos do produto, e os guias de segurança funcional, pode ser acessada com a leitura do código QR contido na tampa frontal. As ferramentas de PC e o MyDrive® Energy podem ser baixados em www.danfoss.com.

Este guia fornece informações importantes sobre como evitar lesões e danos ao equipamento ou sistema. Ignorar estas informações pode levar à morte, a lesões graves ou a danos graves ao equipamento.

- Certifique-se de entender completamente os perigos e as medidas de segurança presentes na aplicação.

- Antes de realizar qualquer trabalho elétrico no conversor, bloqueie e sinalize todas as fontes de energia para o conversor.

### ADVERTÊNCIA

#### IÇAMENTO DE CARGA PESADA

O drive pode ser pesado. Levantar objetos pesados incorretamente pode resultar em morte, lesões ou danos materiais.

- Siga as normas de segurança locais sobre içamento.

- Verifique o peso do conversor. O peso é fornecido na parte externa da caixa de transporte.

- Se equipamento de içamento for usado, certifique-se de que ele esteja em condições de trabalho adequadas e tenha capacidade para levantar com segurança o peso do conversor.

- Tente içar o conversor para verificar o centro da gravidade correto. Reposicione o ponto de içamento se não estiver nivelado.

### ADVERTÊNCIA

#### TENSÃO PERIGOSA

Os conversores contêm tensão perigosa quando conectados à alimentação CA ou CC. Caso a instalação, inicialização e manutenção não sejam realizadas por pessoal qualificado, podem ocorrer mortes ou lesões graves.

- Somente pessoal qualificado deve realizar a instalação, inicialização e manutenção.

### ADVERTÊNCIA

#### TEMPO DE DESCARGA

O conversor contém capacitores no barramento CC, que podem permanecer carregados até mesmo quando o conversor não estiver ligado. Pode haver alta tensão presente mesmo quando as luzes indicadoras de advertência estiverem apagadas. Se o tempo especificado após a energia ter sido desligada não for aguardado para executar ou serviço de manutenção, isto pode resultar em morte ou ferimentos graves.

- Pare o motor

- Desconecte todas as fontes de alimentação, incluindo motores de ímã permanente.

- Aguarde os capacitores se descarregarem por completo. O tempo de descarga está especificado no drive. l Verifique a descarga completa medindo os níveis de tensão CA de entrada e do barramento CC.

<span id="page-66"></span>

### ADVERTÊNCIA

#### PARTIDA ACIDENTAL

Quando o conversor está conectado à rede elétrica CA, ou conectado aos terminais CC, o motor pode dar partida a qualquer momento, gerando risco de morte, ferimentos graves e danos à propriedade ou ao equipamento.

- Pare o conversor e o motor antes de configurar parâmetros.

- Certifique-se de que o conversor não possa ser iniciado por interruptor externo, um comando de fieldbus, um sinal de referência de entrada do painel de controle ou após uma condição de falha resolvida.

- Por razões de segurança, desconecte o conversor da rede elétrica sempre que houver necessidade de evitar a partida involuntária do motor.

- Verifique se o conversor, o motor e qualquer equipamento acionado está pronto para ser operado.

### ADVERTÊNCIA

#### PERIGO DE CHOQUE ELÉTRICO E INCÊNDIO

O drive pode causar corrente CC no condutor de aterramento em uma rede elétrica flutuante/não aterrada quando uma fase se torna aterrada. A não utilização de um dispositivo diferencial residual (RCD) Tipo B pode resultar em choque elétrico ou incêndio.

- Utilize um dispositivo operado por corrente residual (RCD) do Tipo B no lado da alimentação.

### ADVERTÊNCIA

#### RISCO DE CHOQUE ELÉTRICO

Devido à capacitância parasita do cabo de motor blindado, as correntes de fuga excedem 3,5 mA. Não aterrar o conversor corretamente pode resultar em morte ou lesões graves.

- Certifique-se de que a dimensão mínima do condutor de aterramento está em conformidade com as normas de segurança locais para equipamentos de elevada corrente de fuga.

- Use um condutor de aterramento reforçado de acordo com a norma IEC 60364-5-54 cl. 543.7 ou as normas de segurança locais para equipamentos com corrente de fuga > 3,5 mA.

- Para aterramento reforçado:

Use um condutor de aterramento com uma seção transversal mínima de 10 mm<sup>2</sup> (8 AWG) Cu ou 16 mm<sup>2</sup> (6 AWG) Al, ou um condutor de aterramento adicional com a mesma seção transversal do condutor de aterramento original, conforme especificado na norma IEC 60364-5-54, com uma seção transversal mínima de 2,5 mm<sup>2</sup> (14 AWG) mecanicamente protegida ou de 4 mm<sup>2</sup> (12 AWG) não mecanicamente protegida.

Use um condutor de aterramento dentro de um gabinete metálico ou protegido em todo o seu comprimento contra danos mecânicos.

Use um condutor de aterramento que faça parte de um cabo de energia multicondutor com seção transversal mínima do condutor de PE de 2,5 mm<sup>2</sup> (14 AWG) conectado permanentemente ou por um conector industrial. O cabo de energia multicondutor deve ser instalado com um alívio de tensão adequado.

<span id="page-67"></span>

### ADVERTÊNCIA

#### RISCO DE FALHA INTERNA

Uma falha interna no conversor pode resultar em lesões graves quando o conversor não estiver fechado corretamente.

- Certifique-se de que todas as tampas de segurança estejam no lugar e bem presas, antes de aplicar energia.

### ADVERTÊNCIA

#### ISOLAMENTO DO TERMISTOR

Risco de lesões a pessoas ou danos ao equipamento.

l Para atender aos requisitos de isolamento PELV, empregue apenas termistores com isolamento reforçado ou duplo.

### ADVERTÊNCIA

#### PERIGO DE INCÊNDIO - CONDIÇÃO ESPECIAL

Os produtos Open Type/IP20 com indicação de condição especial na etiqueta não oferecem mitigação abrangente dos riscos de incêndio.

- Instale o conversor de frequência Open Type/IP20 dentro de um gabinete metálico suplementar ou em uma área não combustível e de acesso restrito que ofereça proteção adequada contra a propagação de incêndio.

### AVISO

#### DELTA ATERRADA

O drive não foi projetado para operar em uma rede elétrica delta aterrada em uma das fases.

### AVISO

#### CALOR EXCESSIVO E DANOS AO PATRIMÔNIO

A sobrecorrente pode gerar calor excessivo dentro do drive. Não fornecer uma proteção contra sobrecorrente pode resultar em riscos de incêndio e danos materiais.

- Utilize dispositivos de proteção adicionais, como fusíveis, proteção contra sobrecarga do motor ou um protetor de circuito do motor (MCP), entre o drive e o motor em aplicações com múltiplos motores.

- Os dispositivos de proteção são necessários para fornecer proteção contra curto-circuito e sobrecorrente. Se os fusíveis e disjuntores não forem fornecidos de fábrica, o instalador deverá providenciá-los. Consulte o guia de projeto para obter mais informações.

### AVISO

#### DANOS AO MOTOR

A proteção contra sobrecarga do motor não está ativa por default. A não configuração da função ETR significa que a proteção contra sobrecarga do motor não será fornecida, podendo causar danos ao motor em caso de superaquecimento.

l Para fornecer proteção de sobrecarga do motor classe 20, ative a função ETR. Para obter mais informações, consulte o guia de programação.

## 1.6 Ferramentas necessárias

- Auxílio de elevação

<span id="page-68"></span>

- Fita métrica

- Furadeira com brocas variadas

- Chaves de fenda (Torx, Phillips, fenda)

- Chave inglesa com soquetes de 7–17 mm

- Prolongamentos de soquetes

- Perfurador de chapa metálica e/ou alicate

- Crimpador de fios

## 1.7 Vericação de envio e do seu conteúdo

Verifique se os itens fornecidos e as informações na etiqueta do produto correspondem ao pedido. A etiqueta do produto está localizada na parte externa do conversor. Use um leitor de código de barras compatível com Data Matrix ECC 200 para obter do código 2D na etiqueta do produto o código do modelo, o código, o número de série e a data de fabricação.

![](_img/p0068-11.png){width=678px}

Figura **1: Exemplo de uma etiqueta de produto**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Código do tipo</td><td>2</td><td>Código (P/N) e número de série (S/N)</td></tr>
<tr><td>3</td><td>Valor nominal da potência</td><td>4</td><td>Tensão, frequência e corrente de entrada/saída</td></tr>
<tr><td>5</td><td>Características nominais de proteção do gabinete metálico</td><td>6</td><td>Tamanho do gabinete</td></tr>
<tr><td>7</td><td>Código 2D</td><td>8</td><td>Etiqueta do produto com tempo de descarga</td></tr>
</table>
</div>

## 1.8 Instalação compatível com EMC

Para obter mais informações, consulte o guia de design ou de operação.

- Use cabos blindados para a saída do motor (são aceitáveis cabos não blindados em conduítes metálicos), freio, CC e fiação de controle.

<span id="page-69"></span>

- Certifique-se de que os cabos de motor, freio e CC sejam o mais curto possível para reduzir o nível de interferência de todo o sistema. Forneça uma distância mínima de 200 mm (7,9 pol.) entre os cabos de entrada da rede elétrica, cabos do motor e cabos de controle.

- Utilize grampos de aterramento EMC adequados para garantir um bom contato elétrico entre a placa de montagem, os parafusos de fixação e a estrutura metálica do gabinete.

- Se houver uma diferença de potencial de tensão nos pontos de conexão da blindagem, conecte um fio de equalização de baixa impedância em paralelo ao cabo blindado.

- Ao usar relés, cabos de controle, uma interface de sinal, fieldbus ou freio, conecte a blindagem ao gabinete metálico nas duas extremidades. Se o caminho de aterramento apresentar alta impedância, ruído ou conduzir corrente, interrompa a conexão da blindagem em 1 das extremidades para evitar loops de corrente de terra.

## 1.9 Instalação do drive

### ADVERTÊNCIA

#### PERIGO DE CHOQUE

Tocar em um motor, rede elétrica ou plugue ou terminal de conexão CC descobertos pode resultar em morte ou lesões graves.

- Todos os plugues e tampas de proteção de terminal de motor, rede elétrica e conexões CC precisam ser instalados dentro do gabinete IP20 para fornecer características nominais de proteção IP20. Se o plugue e as tampas dos terminais não estiverem instalados, as características nominais de proteção serão consideradas como IP00.

**O local de instalação é importante.** Para instalação em painel, consulte o guia de design específico do produto.

A corrente de saída total estará disponível quando estas condições de instalação forem atendidas. Para temperaturas e altitudes fora desse intervalo, consulte as seções de _Derating_ no guia de design.

- Temperatura máxima do ar circundante: veja a etiqueta do produto.

- Temperatura mínima do ar circundante: 0<sup>º</sup> C (32<sup>º</sup> F).

- Altitude < 1.000 m (3.280 pés) acima do nível do mar.

   1. Identifique o tamanho do gabinete. Consulte Figura <u>1.</u>

   2. Identifique todos os opcionais que precisam de fiação e setup adicionais por meio do código do tipo. Consulte a etapa 1 na seção _Ilustrações_ .

A leitura do código QR na tampa abre a página de pesquisa de documentação. Use o número do opcional para procurar documentação relacionada. Por exemplo, use MCA 120 para procurar a documentação do VLT® PROFINET MCA 120.

3. Certifique-se de que o ambiente operacional e a instalação elétrica atendam aos seguintes requisitos.

   - a. Interno não condicionado/grau de poluição 2.

   - b. Categoria de sobretensão 3.

4. Revise o diagrama de fiação. Consulte a etapa 2 na seção _Ilustrações_ .

Toda a fiação deverá estar em conformidade com as regulamentações locais e nacionais com relação à seção transversal e aos requisitos de temperatura ambiente. Conexões soltas podem causar falhas no equipamento ou menor desempenho. Aperte os terminais de acordo com o valor de torque adequado mostrado na etapa 9, na seção _Ilustrações_ .

<span id="page-70"></span>

5. Consulte as especificações dos fusíveis e disjuntores. Em certos casos, um tamanho de gabinete específico é mostrado entre parênteses, o que indica que o item se aplica somente a esse tamanho de gabinete específico. Consulte a etapa 3 na seção _Ilustrações_ .

O conversor é adequado para uso em um circuito capaz de fornecer características nominais da corrente de curto-circuito (SCCR) de até 100 kA a 480/600 V. Para saber as características nominais do disjuntor e da chave SCCR, consulte o guia de design específico do produto.

6. Revise as especificações do cabo de energia. A etapa 4 na seção _Ilustrações_ mostra os tamanhos máximos dos cabos.

Use fio de cobre com características nominais mínimas de 70<sup>º</sup> C (158<sup>º</sup> F). Para fio de alumínio, consulte o guia de design específico do produto.

7. Instale o conversor seguindo os passos enumerados na seção _Ilustrações_ . Certas ilustrações/etapas se referem a tamanhos específicos de gabinete e são marcadas como tais.

   - a. Prenda os componentes da sacola de acessórios no conversor. Consulte a etapa 5 na seção _Ilustrações_ .

Consulte a etiqueta do produto para identificar o tipo de proteção (Chassi/IP20 ou Tipo 1/IP21). Em determinadas regiões, as peças IP21 podem vir instaladas de fábrica. No entanto, essas peças devem ser removidas temporariamente para permitir a instalação de outros acessórios e do cabeamento de potência.

- b. Monte o conversor sobre - ou junto a - uma superfície de montagem sólida e não inflamável, tal como concreto ou metal. Garanta uma refrigeração adequada fornecendo espaço livre mínimo acima e abaixo do conversor. Consulte a etapa 6 na seção _Ilustrações_ .

- c. Crie aberturas na placa de entrada de cabos. Consulte a etapa 7 na seção _Ilustrações_ .

- d. Instale a fiação de controle. Consulte a etapa 8 na seção _Ilustrações_ .

- e. Instale a fiação de aterramento, a fiação do motor e, por fim, a fiação da rede elétrica. Consulte a etapa 9 na seção _Ilustrações_ .

Para unidades Tipo 1/IP21, instale as peças sombreadas mostradas na etapa 5.1 na seção _Ilustrações_ .

   - f. Passe os cabos de controle para o lado esquerdo de todos os conversores, exceto para B3. Para conversores B3, passe os cabos de controle para o lado direito.

8. Fixe bem a tampa no conversor.

9. Faça a configuração inicial do conversor e do motor. Consulte o guia de programação específico do produto.

Os opcionais de segurança funcional exigem fiação adicional e configuração de parâmetros. Consulte o guia de operação de segurança funcional específico, como o _Guia de Operação de Safe Torque Off_ , para obter mais informações sobre como instalar o opcional de segurança.

## 1.10 Fire Mode/Modo de emergência

Ao funcionar em Fire Mode/Modo de emergência, o conversor de frequência pode ser programado para se sacrificar para que a aplicação (por exemplo, ventilação ou bombas de água) continue funcionando pelo máximo de tempo possível.

Antes de ativar o modo de incêndio/emergência, certifique-se de que todos os parâmetros relevantes para o motor e a aplicação estão configurados corretamente. A Danfoss recomenda executar a aplicação a partir da velocidade mínima para a máxima e, em seguida, parar completamente a aplicação para verificar se ela funciona corretamente sem acionar quaisquer advertências ou alarmes no painel de controle local. Caso essa etapa não seja realizada antes de ativar o Fire Mode/Modo de emergência, pode ocorrer a perda da garantia. Para obter mais instruções sobre a configuração do Fire Mode/Modo de emergência, consulte o Grupo do parâmetro 24-** Funções da Aplicação 2 no guia de programação específico do produto ou entre em contato com o escritório localDanfoss.

<span id="page-71"></span>

## 1.11 Perdas de energia e eciência

Para obter dados de perda de energia, incluindo perdas de carga parcial, consulte <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>
