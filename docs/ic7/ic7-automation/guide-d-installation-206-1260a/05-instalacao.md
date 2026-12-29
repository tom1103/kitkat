# 1 Instalação

## 1.1 Conscientização sobre segurança e instalação

Um guia de instalação rápido e um guia de segurança são fornecidos com o conversor. Antes de iniciar a instalação, leia todas as orientações e precauções de segurança contidas no guia de segurança (136R0243). Para obter detalhes sobre segurança cibernética, consulte _Recursos de segurança_ no guia de aplicação (136R0283). O guia de design e o guia de aplicação podem ser baixados em <u>[https://](https://www.danfoss.com/service-and-support) [www.danfoss.com/service-and-support.](https://www.danfoss.com/service-and-support)</u>

## 1.2 Ferramentas necessárias

- Auxílio de elevação

- Trena

- Chave com extensões e soquetes de 8, 17, 19 mm

- Chaves Torx e de fenda (T25, SL1 e SL2)

- Crimpador de fios

- Perfurador de chapa metálica e/ou alicate para a placa de entrada de cabos

## 1.3 Vericação de envio e do seu conteúdo

Certifique-se de que os itens fornecidos e as informações contidas na etiqueta do produto correspondam à confirmação do pedido. A etiqueta do produto fica localizada no canto inferior direito da porta externa e também no interior do conversor.

![](_img/p0019-14.png){width=682px}

Figura **1: Exemplo de uma etiqueta de produto**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Código do modelo (o código 2D mostra o código completo do modelo)</td><td>2</td><td>Código (P/N) e número de série (S/N)</td></tr>
<tr><td>3</td><td>Valor nominal da potência</td><td>4</td><td>Tensão, frequência e corrente de entrada e saída</td></tr>
</table>
</div>

<span id="page-20"></span>

- 5 Data de fabricação (AASS)

- 5 Data de fabricação (AASS) 6 Código 2D – acessível usando um leitor de código de barras compatível com Datamatrix ECC 200 – contendo o código do modelo, o código, o número de série e a data de fabricação

- 7 Tipo de chassi 8 Código de conformidade

## 1.4 Instalação compatível com EMC

Para instalações compatíveis com EMC, consulte o guia de design ou de operação e siga as instruções de instalação elétrica.

- Use cabos blindados para o motor (são aceitáveis cabos não blindados em conduítes metálicos) e fiação de controle.

- Conecte a blindagem aos gabinetes nas duas extremidades. Se houver uma diferença de potencial de tensão nos pontos de conexão da blindagem, conecte um fio de equalização de baixa impedância paralelo ao cabo blindado. Caso contrário, quebre a conexão da blindagem em uma extremidade para evitar circuitos de corrente de terra.

- Certifique-se de que os cabos de motor sejam o mais curtos possível para reduzir o nível de interferência de todo o sistema.

- Forneça uma separação mínima de 200 mm (7,9 pol.) entre os cabos de entrada da rede elétrica, cabos do motor e cabos de controle.

- Coloque as correntes de volta na unidade usando uma placa de montagem metálica. Garanta um bom contato elétrico da placa de montagem com os parafusos de montagem até o chassi do conversor.

## 1.5 Instalação do drive

### ADVERTÊNCIA

#### PERIGO DE CHOQUE

Tocar em um motor, rede elétrica ou plugue ou terminal de conexão CC descobertos pode resultar em morte ou lesões graves.

- Todos os plugues e tampas de proteção de terminal de motor, rede elétrica e conexões CC precisam ser instalados dentro do gabinete IP20 para fornecer características nominais de proteção IP20. Se o plugue e as tampas dos terminais não estiverem instalados, as características nominais de proteção serão consideradas como IP00.

O local de instalação é importante. A corrente de saída total estará disponível quando estas condições de instalação forem atendidas. Para temperaturas e altitudes fora dessa faixa, consulte a seção de _Derating_ no guia de design.

- Temperatura máxima do ar ambiente para operação de sobrecarga alta: média de 45 ºC (113 ºF) ao longo de 24 h e de 50 ºC (122 ºF) por 1 h. Para sobrecarga baixa, temperatura máxima do ar ambiente: média de 40 ºC (104 ºF) ao longo de 24 h e de 45 ºC (113 ºF) por 1 h.

- Temperatura do ar ambiente mínima: -30 °C (-22 °F).

- Altitude < 1.000 m (3.280 pés) acima do nível do mar.

   1. Identifique o tipo de chassi. Consulte Figura <u>1.</u>

   2. Certifique-se de que o ambiente operacional e a instalação elétrica atendam às seguintes normas.

      - a. Interno não condicionado/grau de poluição 2.

      - b. Categoria de sobretensão 3.

   3. Revise o diagrama de fiação. Veja a etapa 1 da ilustração.

<span id="page-21"></span>

Toda a fiação deverá estar em conformidade com as regulamentações locais e nacionais com relação à seção transversal e aos requisitos de temperatura ambiente. Conexões soltas podem causar falhas no equipamento ou menor desempenho. Aperte os terminais de acordo com o valor de torque adequado indicado na etapa 8 da ilustração.

4. Revise as especificações do fusível. Veja a etapa 2 da ilustração.

O conversor pode ser adequado para uso em um circuito capaz de fornecer características nominais da corrente de curtocircuito (SCCR) de até 100 kA à respectiva tensão nominal do conversor. Para obter as características nominais SCCR da chave de desconexão da rede elétrica, consulte o guia de design.

5. Revise as especificações do cabo de energia. Veja a etapa 3 da ilustração.

Use fio de cobre com características nominais mínimas de 70 ºC (158 ºF). Para fio de alumínio, consulte o guia de design.

6. Instale o conversor seguindo os passos enumerados na seção _Ilustrações_ . Algumas ilustrações/etapas referem-se a tipos de chassi específicos e estão indicadas como tal. Se a ilustração ou a etapa se aplicar a todas as variantes, o segundo caractere no tipo de chassi é substituído por um x. Por exemplo, Fx09 indica FA09, FB09a, FB09c, FK09a e FK09c. Nos casos em que os tipos de chassi FK09 ou FK10 são usados, a ilustração/etapa inclui tanto as variantes de altura padrão (a) quanto a de altura estendida (c).

   - a. Instale os componentes da sacola de acessórios no conversor (etapa 4 da ilustração).

   - b. Monte o conversor sobre ou junto a uma superfície de montagem sólida e não inflamável, como concreto ou metal (etapa 5 da ilustração). Se configurado com o opcional do painel de acesso ao dissipador de calor, forneça espaço para o painel de acesso.

FK09a/FB09a, FK09c/FB09c e FK10a/FB10a podem ser autoportantes se instalados com o kit de pedestal opcional.

   - c. Garanta a refrigeração adequada fornecendo a espaço necessário ao redor do conversor. A montagem na parede exige 225 mm (8,9 pol.) de folgas superior e inferior, enquanto instalações de montagem no piso exigem 225 mm (8,9 pol.) de folga superior apenas.

   - d. Crie as aberturas na placa de entrada de cabos (etapa 6 da ilustração).

   - e. Identifique os terminais para extensões funcionais, fieldbus, potência e conexões de terra (etapa 7 da ilustração).

   - f. Instale a fiação de controle (etapa 8 da ilustração).

   - g. Instale a fiação do motor, da rede elétrica e de aterramento PE (etapa 9 da ilustração).

   - h. Passe os cabos de controle (etapa 10 da ilustração).

7. Fixe bem a tampa no conversor.

8. Faça a configuração inicial do conversor e do motor. Consulte o _Guia de Aplicação Industry da Série iC7_ .

9. Configure o fieldbus. Consulte o _Guia de Aplicação de Fieldbus da Série iC7_ .

## 1.6 Segurança Funcional (Safe Torque Off)

O conversor é enviado com todas as entradas seguras desenergizadas. Sem fiação adicional para os blocos de terminais de E/S segura (X31 e X32), a função STO está sempre ativa e o motor não irá girar. Para obter mais informações, consulte o _Guia de Operação de Segurança Funcional da Série iC7_ (136R0268).

- Para desabilitar a função STO, instale jumpers nos terminais X31 e X32. Consulte a etapa 7.

- Para usar a função STO, conecte um dispositivo de segurança a um ou aos dois blocos de terminais de E/S segura. Consulte a etapa 1. Para evitar que ocorram falhas ou advertências errôneas, qualquer bloco de terminais de E/S segura não utilizado precisa ser desativado usando fios de jumper ou um grampo de jumper. Um grampo de jumper está incluso na sacola de acessórios.

<span id="page-22"></span>

### ADVERTÊNCIA

#### ROTAÇÃO RESIDUAL

A função STO pode ser usada em motores assíncronos, síncronos e de ímã permanente. Podem ocorrer duas falhas no semicondutor de potência do conversor. Ao usar motores síncronos ou de ímã permanente, uma rotação residual pode resultar das falhas. A rotação pode ser calculada como ângulo = 360/(número de polos). A aplicação que usar motores síncronos ou de ímã permanente deve levar em consideração essa rotação residual e assegurar que não representa um risco de segurança. A situação não é relevante para motores assíncronos.

### AVISO

É necessário um teste de comissionamento bem-sucedido da função STO após a instalação inicial e após cada modificação subsequente da instalação ou aplicação envolvendo a função STO.

#### Teste de Comissionamento

Há dois tipos de testes de colocação em funcionamento com base em se o parâmetro de STO está configurado para nova partida manual

(M) ou nova partida automática (A). Para obter mais informações sobre o parâmetro de STO, consulte o guia de aplicação.

- Se _Parâmetro 7.2.1 Resposta do Safe Torque Off_ = _Falha, uma reinicialização será necessária_ ; execute as etapas marcadas com um "M".

- Se _Parâmetro 7.2.1 Resposta do Safe Torque Off_ = _Advertência, não será necessário reinicializar_ ; execute as etapas marcadas com um "A".

Tabela **1: Teste de colocação em funcionamento da funcionalidade de STO**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><th><strong>Tipo de teste</strong></th><th><strong>Etapas de comissionamento</strong></th><th><strong>X</strong></th></tr>
<tr><td>M/A</td><td>Ligue o conversor de frequência.</td><td></td></tr>
<tr><td>M/A</td><td>Verifique se não há falhas de segurança presentes.</td><td></td></tr>
<tr><td>M/A</td><td>Dê a partida no motor.</td><td></td></tr>
<tr><td>M/A</td><td>Sem interromper a alimentação de rede elétrica, remova a alimentação de tensão de 24 V CC dos terminais de entrada de STO por meio do dispositivo de segurança.</td><td></td></tr>
<tr><td>M/A</td><td>Verifique se o motor para por inércia. Esse processo pode levar algum tempo.</td><td></td></tr>
<tr><td>M/A</td><td>Verifique se STO ativado é mostrado no painel de controle ou no registro de eventos.</td><td></td></tr>
<tr><td>M/A</td><td>Se o feedback do STO for usado, verifique se o STO está ativo verificando o estado do feedback do STO.</td><td></td></tr>
<tr><td>M/A</td><td>Reaplique a alimentação de 24 V CC nos dois terminais de entrada de STO.</td><td></td></tr>
<tr><td>M/–</td><td>Verifique se o motor permanece no estado de parada por inércia e se todos os relés conectados permanecem ativados.</td><td></td></tr>
<tr><td>M/–</td><td>Envie um sinal de reset via fieldbus, E/S digital ou painel de controle.</td><td></td></tr>
<tr><td>M/A</td><td>Verifique se o motor dá partida e funciona dentro da faixa de velocidade original.</td><td></td></tr>
</table>
</div>

## 1.7 Perdas de energia e eciência

Para obter dados de perda de energia, incluindo perdas de carga parcial, consulte <u>https://energy.mydrive.danfoss.com</u>

<span id="page-23"></span>
