# 1 Instalação

## 1.1 Conscientização sobre segurança e instalação

Antes de iniciar a instalação, leia todas as orientações de segurança e precauções contidas neste guia de instalação. Documentação adicional, como o guia de operação, o guia de design e o guia de programação específicos do produto, e os guias de segurança funcional, pode ser acessada com a leitura do código QR contido na tampa frontal. As ferramentas do PC e a Calculadora de Eficiência Energética do MyDrive® Energy podem ser baixadas em <u>[www.danfoss.com.](https://www.danfoss.com)</u>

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

<span id="page-73"></span>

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

<span id="page-74"></span>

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

#### TENSÃO INDUZIDA

A tensão induzida por cabos de saída do motor instalados juntos ou próximos a outros cabos de potência pode carregar os capacitores do equipamento, mesmo com a alimentação principal desligada e bloqueada. A não instalação separada dos cabos de saída do motor, ou a não utilização de cabos blindados, pode resultar em morte ou ferimentos graves.

- Instale os cabos de motor de saída em conduítes separados ou utilize cabos blindados.

- Bloqueie/sinalize simultaneamente todos os conversores.

<span id="page-75"></span>

### ADVERTÊNCIA

#### RISCO DE CHOQUE ELÉTRICO

Devido à capacitância parasita do cabo de motor blindado, as correntes de fuga excedem 3,5 mA. Não aterrar o conversor corretamente pode resultar em morte ou lesões graves.

- Certifique-se de que a dimensão mínima do condutor de aterramento está em conformidade com as normas de segurança locais para equipamentos de elevada corrente de fuga.

- Use um condutor de aterramento reforçado de acordo com a norma IEC 60364-5-54 cl. 543.7 ou as normas de segurança locais para equipamentos com corrente de fuga > 3,5 mA.

- Para aterramento reforçado:

Use um condutor de aterramento com uma seção transversal mínima de 10 mm<sup>2</sup> (8 AWG) Cu ou 16 mm<sup>2</sup> (6 AWG) Al, ou um condutor de aterramento adicional com a mesma seção transversal do condutor de aterramento original, conforme especificado na norma IEC 60364-5-54, com uma seção transversal mínima de 2,5 mm<sup>2</sup> (14 AWG) mecanicamente protegida ou de 4 mm<sup>2</sup> (12 AWG) não mecanicamente protegida.

Use um condutor de aterramento dentro de um gabinete metálico ou protegido em todo o seu comprimento contra danos mecânicos.

Use um condutor de aterramento que faça parte de um cabo de energia multicondutor com seção transversal mínima do condutor de PE de 2,5 mm<sup>2</sup> (14 AWG) conectado permanentemente ou por um conector industrial. O cabo de energia multicondutor deve ser instalado com um alívio de tensão adequado.

### ADVERTÊNCIA

#### RISCO DE FALHA INTERNA

Uma falha interna no conversor pode resultar em lesões graves quando o conversor não estiver fechado corretamente.

- Certifique-se de que todas as tampas de segurança estejam no lugar e bem presas, antes de aplicar energia.

### CUIDADO

#### ISOLAMENTO DO TERMISTOR

Risco de lesões a pessoas ou danos ao equipamento.

l Para atender aos requisitos de isolamento PELV, use apenas termistores com isolamento reforçado ou duplo.

### AVISO

#### DELTA ATERRADA

O drive não foi projetado para operar em uma rede elétrica delta aterrada em uma das fases.

<span id="page-76"></span>

### AVISO

#### CALOR EXCESSIVO E DANOS AO PATRIMÔNIO

A sobrecorrente pode gerar calor excessivo dentro do drive. Não fornecer uma proteção contra sobrecorrente pode resultar em riscos de incêndio e danos materiais.

- Utilize dispositivos de proteção adicionais, como fusíveis, proteção contra sobrecarga do motor ou um protetor de circuito do motor (MCP), entre o drive e o motor em aplicações com múltiplos motores.

- Os dispositivos de proteção são necessários para fornecer proteção contra curto-circuito e sobrecorrente. Se os fusíveis e disjuntores não forem fornecidos de fábrica, o instalador deverá providenciá-los. Consulte o guia de projeto para obter mais informações.

### AVISO

#### DANOS AO MOTOR

A proteção contra sobrecarga do motor não está ativa por default. A não configuração da função ETR significa que a proteção contra sobrecarga do motor não será fornecida, podendo causar danos ao motor em caso de superaquecimento.

- Para fornecer proteção de sobrecarga do motor classe 20, ative a função ETR. Para obter mais informações, consulte o guia de programação.

## 1.6 Ferramentas necessárias

- Auxílio de elevação

- Fita métrica

- Furadeira com brocas variadas

- Chaves de fenda (Torx, Phillips, fenda)

- Chave inglesa com soquetes de 7–17 mm

- Prolongamentos de soquetes

- Perfurador de chapa metálica e/ou alicate

- Crimpador de fios

## 1.7 Vericação de envio e do seu conteúdo

Verifique se os itens fornecidos e as informações na etiqueta do produto correspondem ao pedido. A etiqueta do produto está localizada na parte externa do conversor. Use um leitor de código de barras compatível com Data Matrix ECC 200 para obter do código 2D na etiqueta do produto o código do modelo, o código, o número de série e a data de fabricação.

<span id="page-77"></span>

![](_img/p0077-03.png){width=568px}

- 1 Código do tipo 2 Número de peça e número de série 3 Valor nominal da potência 4 Tensão, frequência e corrente de entrada/saída 5 Características nominais de proteção do gabinete 6 Tamanho do gabinete metálico

- 7 Código 2D 8 Etiqueta do produto com tempo de descarga

Figura **1: Exemplo de uma etiqueta de produto**

## 1.8 Instalação compatível com EMC

Para obter mais informações, consulte o guia de design ou de operação.

- Use cabos blindados para a saída do motor (são aceitáveis cabos não blindados em conduítes metálicos), freio, CC e fiação de controle.

- Certifique-se de que os cabos de motor, freio e CC sejam o mais curto possível para reduzir o nível de interferência de todo o sistema. Forneça uma distância mínima de 200 mm (7,9 pol.) entre os cabos de entrada da rede elétrica, cabos do motor e cabos de controle.

- Utilize grampos de aterramento EMC adequados para garantir um bom contato elétrico entre a placa de montagem, os parafusos de fixação e a estrutura metálica do gabinete.

- Se houver uma diferença de potencial de tensão nos pontos de conexão da blindagem, conecte um fio de equalização de baixa impedância paralelo ao cabo blindado.

- Ao utilizar relés, cabos de controle, uma interface de sinal, fieldbus ou freio, conecte a blindagem ao gabinete em ambas as extremidades. Se o caminho de aterramento apresentar alta impedância, ruído ou estiver conduzindo corrente, interrompa a conexão da blindagem em uma das extremidades para evitar loops de corrente de aterramento.

## 1.9 Instalação do drive

<span id="page-78"></span>

### ADVERTÊNCIA

#### PERIGO DE CHOQUE

Tocar em um motor, rede elétrica ou plugue ou terminal de conexão CC descobertos pode resultar em morte ou lesões graves.

- Todos os plugues e tampas de proteção de terminal de motor, rede elétrica e conexões CC precisam ser instalados dentro do gabinete IP20 para fornecer características nominais de proteção IP20. Se o plugue e as tampas dos terminais não estiverem instalados, as características nominais de proteção serão consideradas como IP00.

O local de instalação é importante.

A corrente de saída total estará disponível quando estas condições de instalação forem atendidas. Para temperaturas e altitudes fora dessa faixa, consulte as seções de _Derating_ no guia de design específico do produto.

- Temperatura ambiente máxima: média de 45<sup>º</sup> C (113<sup>º</sup> F) ao longo de 24 horas e de 50<sup>º</sup> C (122<sup>º</sup> F) por 1 hora.

- Temperatura ambiente mínima: 0<sup>º</sup> C (32<sup>º</sup> F).

- Altitude < 1.000 m (3.280 pés) acima do nível do mar.

   1. Identifique o tamanho do gabinete (E1h, E2h, E3h, E4h). Consulte Figura <u>1.</u>

   2. Identifique todos os opcionais que precisam de fiação e setup adicionais por meio do código do tipo. Consulte a etapa 1 na seção _Ilustrações_ .

A leitura do código QR na tampa abre a página de pesquisa de documentação. Use o número do opcional para procurar documentação relacionada. Por exemplo, use MCA 120 para procurar a documentação do VLT® PROFINET MCA 120.

3. Certifique-se de que o ambiente operacional e a instalação elétrica atendam às seguintes normas.

   - a. Interno não condicionado/grau de poluição 2.

   - b. Categoria de sobretensão 3.

   - c. Umidade relativa: 5%–95% (IEC 721-3-3; Classe 3K3 (não condensante) durante operação)

   - d. Os chassis IP20/UL Tipo Aberto são projetados para instalação em painéis elétricos.

4. Revise o diagrama de fiação. Consulte a etapa 2 na seção _Ilustrações_ .

Toda a fiação deverá estar em conformidade com as regulamentações locais e nacionais com relação à seção transversal e aos requisitos de temperatura ambiente. Conexões soltas podem causar falhas no equipamento ou menor desempenho. Aperte os terminais de acordo com o valor de torque adequado mostrado na etapa 9, na seção _Ilustrações_ .

5. Revise as especificações dos fusíveis, da chave seccionadora da rede e do disjuntor da rede elétrica. Consulte a etapa 3 na seção _Ilustrações_ .

O drive pode ser adequado para uso em um circuito capaz de fornecer até 100 kA de corrente de curto-circuito nominal (SCCR) em 480/600 V. Para saber as características nominais do disjuntor e da chave SCCR, consulte o guia de design específico do produto.

6. Revise as especificações do cabo de energia. Para o tamanho máximo e a quantidade de cabos de energia, consulte a etapa 4 da seção _Ilustrações._

Os cabos e o hardware não estão incluídos. Use fio de cobre com características nominais mínimas de 70<sup>º</sup> C (158<sup>º</sup> F). Para fio de alumínio, consulte o guia de design específico do produto.

<span id="page-79"></span>

7. Instale o drive seguindo as etapas numeradas na seção _Ilustrações_ . Certas ilustrações/etapas se referem a tamanhos específicos de gabinete e são marcadas como tais.

   - a. Prenda os componentes da sacola de acessórios no conversor. Consulte a etapa 5 na seção _Ilustrações_ .

Para os drives E3h e E4h, determinadas etapas se aplicam apenas aos drives que possuem a opção RFI.

- b. Monte o conversor sobre - ou junto a - uma superfície de montagem sólida e não inflamável, tal como concreto ou metal. Garanta uma refrigeração adequada fornecendo espaço livre mínimo acima e abaixo do conversor. Consulte a etapa 6 da seção _Ilustrações_ .

E1h e E2h são de montagem no piso e E3h-E4h são de montagem na parede.

   - c. Crie as aberturas na placa de entrada de cabos. Consulte a etapa 7 na seção _Ilustrações_ .

   - d. Instale a fiação do motor, da rede elétrica e de aterramento. Consulte a etapa 8 na seção _Ilustrações_ .

   - e. Instale a fiação de controle. Consulte a etapa 9 na seção _Ilustrações_ .

   - f. Passe os cabos de controle. Consulte a etapa 10 na seção _Ilustrações_ .

8. Fixe bem a tampa no conversor.

9. Faça a configuração inicial do conversor e do motor. Consulte o guia de programação específico do produto.

Os opcionais de segurança funcional exigem fiação adicional e configuração de parâmetros. Consulte o guia de operação de segurança funcional específico, como o _Guia de Operação de Safe Torque Off_ , para obter mais informações sobre como instalar o opcional de segurança.

## 1.10 Fire Mode/Modo de emergência

Ao funcionar em Fire Mode/Modo de emergência, o conversor de frequência pode ser programado para se sacrificar para que a aplicação (por exemplo, ventilação ou bombas de água) continue funcionando pelo máximo de tempo possível.

Antes de ativar o modo de incêndio/emergência, certifique-se de que todos os parâmetros relevantes para o motor e a aplicação estão configurados corretamente. A recomenda executar a aplicação a partir da velocidade mínima para a máxima e, em seguida, parar completamente a aplicação para verificar se ela funciona corretamente sem acionar quaisquer advertências ou alarmes no painel de controle local. Caso essa etapa não seja realizada antes de ativar o Fire Mode/Modo de emergência, pode ocorrer a perda da garantia. Para obter mais instruções sobre a configuração do Fire Mode/Modo de emergência, consulte o Grupo do parâmetro 24-** Funções da Aplicação 2 no guia de programação específico do produto ou entre em contato com o escritório local.

## 1.11 Perdas de energia e eciência

Para obter dados de perda de energia, incluindo perdas de carga parcial, consulte <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>
