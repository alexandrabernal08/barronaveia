# Guia da caixa vazada de concreto: fôrma impressa em partes

*Escola de cerâmica Barro na Veia*

Caixa quadrada **aberta em cima e embaixo**, como as caixas de concreto pré-moldado da foto de referência.

- **Medidas por fora:** **30 × 30 × 30 cm**. O concreto não encolhe, então a caixa sai com a medida da fôrma.
- **Parede:** **2 cm na borda de cima**, engrossando até ~2,5 cm embaixo.
- **Peso:** ~7,5 L de concreto, uns **16–17 kg** de caixa.

![A caixa de concreto](imagens/caixa_concreto_peca.png)

## Como a fôrma funciona

A caixa é maior que a mesa da impressora, então a fôrma é feita de **peças que se aparafusam**:

- **Fôrma externa:** 8 cantos em L, iguais, em 2 andares de 15 cm. As emendas ficam no meio de cada face.
- **Miolo (fôrma de dentro):** 8 cantos em L, 4 para cada andar.
- **Base:** 4 cantos com um **ressalto** que encaixa entre a fôrma externa e o miolo e garante a parede certa embaixo.
- **Travessas de cima:** 8 barrinhas que prendem a fôrma externa ao miolo no topo e garantem a parede certa em cima.

**Por que a parede é mais grossa embaixo:** o miolo tem **saída de 1°**, ou seja, é um pouco mais largo em cima. Sem isso, o concreto agarra no miolo e ele não sai mais. Com a saída, o miolo sai **inteiro, puxado para cima**. Por fora a caixa fica reta, porque a fôrma externa é desaparafusada e sai pelos lados.

![Corte da fôrma](imagens/caixa_concreto_corte.png)

![Fôrma explodida: base, cantos de fora (lilás), miolo (verde) e travessas (amarelo)](imagens/caixa_concreto_explodida.png)

## Peças para imprimir (pasta `stl/caixa_concreto/`)

![As peças](imagens/caixa_concreto_pecas.png)

| Peça | Imprimir | Tamanho (mm) | Link |
|---|---|---|---|
| Canto da fôrma externa | **7x** | 169 × 169 × 152 | [externa_canto.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/caixa_concreto/externa_canto.stl) |
| Canto da fôrma externa com logo | 1x | 169 × 169 × 152 | [externa_canto_logo.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/caixa_concreto/externa_canto_logo.stl) |
| Canto do miolo, andar de baixo | 4x | 127 × 127 × 152 | [miolo_baixo.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/caixa_concreto/miolo_baixo.stl) |
| Canto do miolo, andar de cima | 4x | 130 × 130 × 152 | [miolo_cima.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/caixa_concreto/miolo_cima.stl) |
| Canto da base | 4x | 172 × 172 × 9 | [base_canto.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/caixa_concreto/base_canto.stl) |
| Travessa de cima | 8x | 16 × 61 × 5 | [travessa_topo.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/caixa_concreto/travessa_topo.stl) |

**Atenção:** o miolo de baixo e o de cima **são diferentes**, por causa da saída. Não troque.

![O canto com o logo da escola](imagens/caixa_concreto_logo.png)

**Impressão** (Ender 3 V3 KE, PLA; use a pasta `impressao/creality_print/` como base):

- **Cantos (externos e do miolo):** **em pé**, como na foto das peças, sem suporte. Use 4 paredes (perímetros), 5 camadas em cima e embaixo, 20% de preenchimento e brim.
- **Base e travessas:** deitadas.
- **Furos:** são para **M5**. Se saírem apertados, passe uma broca de 5,5 mm.

**Ferragens:**

- **128 parafusos M5 × 20**, com porca e arruela: 32 no pé, 32 na emenda dos andares, 48 nas emendas do meio das faces e 16 nas travessas. Porca borboleta agiliza.
- Desmoldante para concreto, ou óleo mineral.
- Fita larga ou massa de calafetar, para vedar as emendas.

## Montagem

1. **Base:** coloque os 4 cantos da base numa **superfície plana e nivelada**, formando o quadrado.
2. **Miolo de baixo:** monte os 4 cantos sobre a base, por dentro do ressalto. Aparafuse as emendas do meio das faces e as abas de baixo na base.
3. **Fôrma externa de baixo:** monte os 4 cantos por fora do ressalto e aparafuse do mesmo jeito.
4. **Andar de cima:** monte o miolo de cima e a fôrma externa de cima, aparafusando as abas de baixo deles nas abas de cima do andar de baixo. O canto com logo vai por fora.
5. **Travessas:** aparafuse as 8 travessas no topo, ligando as abas de cima da fôrma externa às do miolo.
6. **Vedação:** vede as emendas **por fora** com fita ou massa, para a nata do concreto não vazar.
7. **Desmoldante:** passe em todas as faces que encostam no concreto, sem deixar empoçar.

## Concretagem

Com parede de 2 cm, use **argamassa forte ou microconcreto**, sem brita grossa.

| Para 1 caixa (~8 L, já com 10% de sobra) | Quantidade |
|---|---|
| Cimento CP-II ou CP-V | ~4 kg |
| Areia média lavada (peneirada) | ~11 kg |
| Água | ~1,8 L (vá colocando aos poucos, até virar uma "farofa molhada" que escorre devagar) |
| Fibra de polipropileno (opcional, menos trincas) | 1 punhado |

Outra opção é um **saco de microconcreto ou graute pronto**, seguindo a embalagem.

1. **Encha em camadas** de ~5 cm, em volta da caixa toda.
2. **Adense:** a cada camada, cutuque com uma vareta e **bata na fôrma** com um martelo de borracha, para subir as bolhas de ar.
3. **Acabamento:** encha até o topo e alise com a colher de pedreiro.
4. **Cura inicial:** cubra com plástico e espere **24–48 h** sem mexer.

## Desforma

1. Tire as **travessas**.
2. Desaparafuse as **emendas do miolo com a fôrma externa**: as abas do pé e a emenda entre os andares.
3. **Puxe o miolo para cima.** Primeiro o andar de cima, depois o de baixo, que passa folgado. Se agarrar, bata de leve por dentro, nas abas.
4. Desaparafuse a **fôrma externa** e tire os cantos **pelos lados**, puxando cada um na diagonal, para fora.
5. **Cura úmida:** mantenha a caixa úmida, borrifando água ou coberta com pano molhado e plástico, por **7 dias**.

Lave as peças da fôrma e passe desmoldante de novo antes da próxima caixa.

## Outras medidas

```bash
python3 gerar_caixa_concreto.py --parede 25            # parede de 2,5 cm em cima
python3 gerar_caixa_concreto.py --saida 0.5            # menos saída (parede mais igual; miolo mais difícil de tirar)
python3 gerar_caixa_concreto.py --lado 280 --altura 280
python3 gerar_caixa_concreto.py --montagem             # exporta também a montagem, para conferir
```

Para lado ou altura muito diferentes, confira se as peças ainda cabem na impressora. O gerador avisa se uma peça passar de 220 × 220 × 240 mm.
