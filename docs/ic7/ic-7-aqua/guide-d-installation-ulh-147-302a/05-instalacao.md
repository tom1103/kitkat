# 1 Instalação

## 1.1 Conscientização sobre segurança e instalação

Um guia de instalação e um guia de segurança são fornecidos com o conversor. Antes de instalar o conversor, leia todas as orientações e precauções de segurança contidas no guia de segurança (BH319740379644). Para obter detalhes sobre segurança digital, consulte _Recursos de Segurança_ no _Guia de Aplicação da Série iC7 HVACR_ (AB528130368657) ou no _Guia de Aplicação da Série iC7 Aqua_ (AB493837940842). Mais documentação, incluindo um guia de design e um guia de aplicação, pode ser acessada com a leitura do código QR na tampa frontal.

## 1.2 Ferramentas necessárias

- Auxílio de elevação

- Trena

- Chave com extensões e soquetes de 8, 13, 17, 19 mm

- Chaves Torx e de fenda (T20, T25, SL1 e SL2)

- Crimpador de fios

- Perfurador de chapa metálica e/ou alicate para a placa de entrada de cabos

## 1.3 Vericação de envio e do seu conteúdo

Certifique-se de que os itens fornecidos e as informações contidas na etiqueta do produto correspondam à confirmação do pedido. A etiqueta do produto fica localizada no canto inferior direito da porta externa e também no interior do conversor. Use um leitor de código de barras compatível com Data Matrix ECC 200 para obter, a partir do código 2D na etiqueta do produto, o código do modelo, o número do código, o número de série e a data de fabricação.

![](_img/p0019-14.png){width=450px}

![](_img/p0019-15.png){width=8px}

**Figura 1: Exemplo de etiqueta do produto para o conversor FA10b**

<div class="pdf-table">
<table class="docutils pdf-grid">
<tr><td>1</td><td>Código do modelo</td><td>2</td><td>Código, número de série, data de fabricação (AASS)</td></tr>
<tr><td>3</td><td>Valor nominal da potência</td><td>4</td><td>Tensão, frequência e corrente de entrada e saída</td></tr>
<tr><td>5</td><td>Código de conformidade</td><td>6</td><td>Código 2D</td></tr>
<tr><td>7</td><td>Tipo de chassi</td><td>8</td><td>Designação da placa de controle</td></tr>
</table>
</div>

## 1.4 Instalação compatível com EMC

Para instalações compatíveis com EMC, consulte o guia de design ou de operação e siga as instruções de instalação elétrica.

- Use cabos blindados para o motor (são aceitáveis cabos não blindados em conduítes metálicos) e fiação de controle.

<span id="page-20"></span>

- Conecte a blindagem aos gabinetes nas duas extremidades. Se houver uma diferença de potencial de tensão nos pontos de conexão da blindagem, conecte um fio de equalização de baixa impedância paralelo ao cabo blindado. Caso contrário, quebre a conexão da blindagem em uma extremidade para evitar circuitos de corrente de terra.

- Certifique-se de que os cabos de motor sejam o mais curtos possível para reduzir o nível de interferência de todo o sistema.

- Forneça uma separação mínima de 200 mm (7,9 pol.) entre os cabos de entrada da rede elétrica, cabos do motor e cabos de controle.

- Direcione as correntes da blindagem do cabo de motor de volta para a unidade usando uma placa EMC com braçadeiras ou buchas de cabo. Garanta um bom contato elétrico da placa de montagem com os parafusos de montagem até o chassi do conversor.

### AVISO

#### LIMITES DE EMISSÃO EMC

Este conversor pode afetar a recepção de rádio e não está em conformidade com os limites de emissão para a categoria C1. Com o filtro de RFI desconectado, o conversor atende aos limites da categoria C4, mas não aos da categoria C2.

- Não utilize-o em locais residenciais.

l Entre em contato com a Danfoss para obter assistência com a conformidade C4.

## 1.5 Instalação do conversor

O local de instalação é importante. A corrente de saída total estará disponível quando estas condições de instalação forem atendidas. Para temperaturas e altitudes fora dessa faixa, consulte a seção de _Derating_ no guia de design.

- Para sobrecarga baixa, temperatura máxima do ar ambiente: média de 40<sup>º</sup> C (104<sup>º</sup> F) ao longo de 24 h e de 45<sup>º</sup> C (113<sup>º</sup> F) por 1 h.

- Temperatura do ar ambiente mínima: -30<sup>º</sup> C (-22<sup>º</sup> F).

l

- Altitude < 1.000 m (3.280 pés) acima do nível do mar.

1. Identifique as designações do chassi e da placa de controle. Veja a Ilustração 1.

2. Certifique-se de que o ambiente operacional e a instalação elétrica atendam às seguintes normas.

   - a. Interno não condicionado/grau de poluição 2.

   - b. Categoria de sobretensão 3.

3. Analise o diagrama de fiação com base na designação da placa de controle. Consulte a etapa 1 na seção _Ilustrações_ .

Toda a fiação deverá estar em conformidade com as regulamentações locais e nacionais com relação à seção transversal e aos requisitos de temperatura ambiente. Conexões soltas podem causar falhas no equipamento ou menor desempenho. Aperte os terminais de acordo com o valor de torque adequado mostrado na etapa 9, na seção _Ilustrações_ .

4. Revise as especificações do fusível. Consulte a etapa 2 na seção _Ilustrações_ .

Este produto é adequado para uso em um circuito capaz de fornecer características nominais da corrente de curto-circuito (SCCR) de até 100 kA à respectiva tensão nominal do conversor. Para obter detalhes, consulte a etiqueta do produto. Para as características nominais de corrente de curto-circuito para variantes com desconexão integrada ou disjuntor/ controlador do motor combinado, consulte o guia de design. Para instalações IEC com fusíveis semicondutores, use proteção do circuito de derivação adequada de acordo com as normas locais.

5. Revise as especificações do cabo de energia. Consulte a etapa 3 na seção _Ilustrações_ .

Use fio de cobre com características nominais mínimas de 70 ºC (158 ºF). Para fio de alumínio, consulte o guia de design.

<span id="page-21"></span>

6. Instale o conversor seguindo os passos enumerados na seção _Ilustrações_ . Algumas ilustrações/etapas referem-se a tipos de chassi específicos e estão indicadas como tal.

   - a. Remova ou abra o painel/porta frontal usando uma chave T25.

   - b. Instale os componentes da sacola de acessórios no conversor (etapa 4).

   - c. Monte o conversor sobre ou junto a uma superfície de montagem sólida e não inflamável, como concreto ou metal (etapa 5).

   - d. Garanta a refrigeração adequada fornecendo a espaço necessário ao redor do conversor. Instalações de montagem na parede exigem 225 mm (8,9 pol.) de folgas superior e inferior, enquanto instalações de montagem no piso exigem 225 mm (8,9 pol.) de folga superior apenas.

   - e. Crie as aberturas na placa de entrada de cabos (etapa 6).

   - f. Identifique os terminais para extensões funcionais, fieldbus, potência e conexões de terra (etapa 7).

As aberturas CC+/CC- são somente para serviço. Não utilize-as para divisão da carga.

- g. Instale a fiação do motor, da rede elétrica e de aterramento PE (etapa 8).

Para os gabinetes metálicos FB10b/FK10b, remova o painel sombreado para acessar os terminais. Reinstale e fixe firmemente o painel no conversor usando uma chave T20. Aperte os fixadores com um torque de 1,1 Nm (10 pol-lb).

   - h. Instale a fiação de controle (etapa 9).

   - i. Passe os cabos de controle para o lado esquerdo do gabinete metálico usando os grampos de cabo.

7. Aperte firmemente a(s) tampa(s) do conversor usando uma chave T25. Aperte os fixadores com um torque de 2,3 Nm (20 pollb).

8. Faça a configuração inicial do conversor e do motor. Consulte o _Guia de Aplicação Aqua Série iC7_ ou o _Guia de Aplicação HVACR iC7_ .

9. Configure o fieldbus. Consulte o guia de operação de fieldbus iC7 apropriado.

## 1.6 Segurança Funcional (Safe Torque Off)

O conversor é enviado com todas as entradas seguras desenergizadas. Sem fiação adicional para os blocos de terminais de E/S segura (X31 e X32), a função STO está sempre ativa e o motor não irá girar. Para obter mais informações, consulte o _Guia de Operação de Segurança Funcional iC7-Aqua e iC7-HVACR_ (136R0448).

- Para desabilitar a função STO, instale fios de jumper nos terminais X31 e X32. Consulte a etapa 9 na seção _Ilustrações_ .

- Para usar a função STO, conecte um dispositivo de segurança a um ou aos dois blocos de terminais de E/S segura. Consulte a etapa 1 na seção _Ilustrações_ . Para evitar que ocorram falhas ou advertências errôneas, qualquer bloco de terminais de E/S segura não utilizado precisa ser desativado usando fios de jumper ou um grampo de jumper. Um grampo de jumper está incluso na sacola de acessórios.

### ADVERTÊNCIA

#### ROTAÇÃO RESIDUAL

A função STO pode ser usada para qualquer tipo de motor. Podem ocorrer 2 falhas no semicondutor de potência do conversor. Uma rotação residual pode resultar da falha. A rotação pode ser calculada como ângulo = 360/(número de pares de polos).

- Certifique-se de que essa rotação residual não represente um risco de segurança. A situação não é relevante para motores de indução.

<span id="page-22"></span>

### AVISO

É necessário um teste de colocação em funcionamento bem sucedido da função STO após a instalação inicial e após cada modificação subsequente da instalação ou aplicação envolvendo a função STO.

#### Teste de Comissionamento

Há dois tipos de testes de colocação em funcionamento com base em se o parâmetro de STO está configurado para nova partida manual (M) ou nova partida automática (A). Para obter mais informações sobre o parâmetro de STO, consulte o guia de aplicação.

- Se _Parâmetro 7.3.1 Resposta do Safe Torque Off_ = _Falha, uma reinicialização será necessária_ ; execute as etapas marcadas com um "M".

- Se _Parâmetro 7.3.1 Resposta do Safe Torque Off_ = _Advertência, não será necessário reinicializar_ ; execute as etapas marcadas com um "A".

**Tabela 1: Teste de colocação em funcionamento da funcionalidade de STO**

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

Para obter dados de perda de energia, incluindo perdas de carga parcial, consulte <u>[https://energy.mydrive.danfoss.com.](https://energy.mydrive.danfoss.com)</u>

<span id="page-23"></span>
