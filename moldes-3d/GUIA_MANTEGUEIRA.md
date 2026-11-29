# Guia da mantegueira: moldes de gesso para barbotina

*Escola de cerâmica Barro na Veia*

Mantegueira para **tablete de manteiga de 200 g**, como a da foto de referência. São duas peças, cada uma com o seu molde de **1 peça só**:

- **Tampa:** retangular de cantos redondos, com o topo abaulado. O **puxador em bolinha** é feito num molde pequeno separado e **colado** na tampa.
- **Base:** bandeja rasa com borda. A tampa se apoia por dentro da borda.

![Base com o tablete e a tampa encaixada](imagens/mantegueira_peca.png)

## Medidas (peça pronta, queimada)

| | Peça pronta | No molde (crua, +20%) |
|---|---|---|
| Tablete de 200 g considerado | 10,5 × 6,5 × 3,2 cm | – |
| Tampa (sem a bolinha) | 12,7 × 8,7 × 4,5 cm | 15,2 × 10,4 × 5,4 cm |
| Bolinha (puxador) | Ø 2,0 cm + pescoço Ø 1,1 × 0,4 cm | Ø 2,4 cm |
| Base | 14,3 × 10,3 × 2,0 cm | 17,2 × 12,4 × 2,4 cm |

**Folgas:**

- **Tablete dentro da tampa:** 6 mm de cada lado e 8 mm em cima.
- **Tampa dentro da borda da base:** 3 mm.

Se o tablete da sua marca for diferente, meça e gere de novo: `python3 gerar_mantegueira.py --manteiga-comprimento 110 --manteiga-largura 70 --manteiga-altura 30`.

## Peças para imprimir (pasta `stl/mantegueira/`)

![Matrizes da tampa e da base, com os pinos](imagens/mantegueira_matrizes.png)

| Peça | Imprimir | Tamanho (mm) | Link |
|---|---|---|---|
| Matriz da tampa | 1x | 160 × 112 × 74 | [matriz_tampa.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/matriz_tampa.stl) |
| Matriz da base | 1x | 179 × 131 × 44 | [matriz_base.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/matriz_base.stl) |
| Pino da tampa | 1–2x | Ø 20 × 73 | [pino_tampa.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/pino_tampa.stl) |
| Pino da base | 1–2x | Ø 20 × 43 | [pino_base.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/pino_base.stl) |
| Parede longa | 1x | 254 × 6 × 99 | [parede_longa.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/parede_longa.stl) |
| Parede longa com logo | 1x | 254 × 7 × 99 | [parede_longa_logo.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/parede_longa_logo.stl) |
| Parede curta | 2x | 4 × 187 × 99 | [parede_curta.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/parede_curta.stl) |

As **paredes servem para os dois moldes**: imprima uma vez só. Elas formam uma moldura retangular de **23 × 18,2 cm por dentro**. As paredes curtas entram nos encaixes das longas.

**Impressão:**

- As matrizes vão com a parte larga (o reservatório) na mesa, sem suporte. **Lixe bem** a superfície da peça.
- As **paredes vão em pé**. A parede longa tem 25,4 cm, então imprima **na diagonal da mesa** da Ender, com brim. Use as configurações da pasta `impressao/creality_print/`.
- Os pinos vão em pé, com 100% de preenchimento. No lugar deles, serve uma cavilha de 6 mm cortada no comprimento.
- Passe uma broca de 6 mm no tubo central das matrizes.

## Fazendo cada molde de gesso

Faça um molde por vez: primeiro a tampa, depois a base, usando a mesma moldura.

1. **Pino:** passe vaselina e encaixe o pino por baixo da matriz, até a ponta ficar rente à superfície.
2. **Matriz:** apoie a matriz numa **mesa lisa** (vidro ou fórmica) e vede a junção com um cordão fino de argila.
3. **Moldura:**
    1. Coloque as duas paredes longas, uma de cada lado da matriz.
    2. Encaixe as curtas nos rasgos das longas.
    3. **Centralize:** a distância entre a moldura e a matriz deve ser igual dos quatro lados.
    4. **Amarre** por fora com elástico largo, cinta ou barbante.
4. **Vedação e desmoldante:** vede por fora todas as emendas e a junção com a mesa. Passe desmoldante em tudo.
5. **Gesso:** consistência 70.

    | Molde | Encher até (da mesa) | Gesso | Água |
    |---|---|---|---|
    | Tampa | **9,9 cm** | ~3,1 kg | ~2,2 L |
    | Base | **6,9 cm** | ~2,0 kg | ~1,4 L |

    Marque a altura por dentro da moldura antes de despejar.
6. **Desmolde:**
    1. Espere esquentar e esfriar.
    2. Tire a moldura e **vire o bloco**.
    3. Puxe o pino.
    4. Injete ar ou água com uma seringa de 60 ml no canal.
7. Chanfre as quinas e deixe secar **7 dias**.

## Colando as peças

1. **Encha:** barbotina de colagem (1,75–1,80 g/ml) até o topo do reservatório. Vá completando enquanto o nível baixa.
2. **Espere a parede formar:** 10–20 min para 4–5 mm.
3. **Escorra:** vire o molde por 10–15 min.
4. **Corte:** quando o brilho sumir, corte a sobra seguindo o degrau.
5. **Desenforme:** espere a peça soltar sozinha e vire o molde sobre uma espuma.
6. **Confira o encaixe:** com as duas peças cruas, ponha a tampa na base. As duas encolhem juntas na queima, então se encaixam crus, encaixam depois de queimadas.

## Puxador em bolinha (molde de 2 partes)

Uma bolinha inteira ficaria presa no molde da tampa, porque é mais larga no meio do que no pescoço. Por isso ela tem o **seu próprio molde de 2 partes**, dividido pelo meio.

![Bandejas do molde da bolinha e a bolinha](imagens/mantegueira_bolinha.png)

| Peça | Imprimir | Tamanho (mm) | Link |
|---|---|---|---|
| Bandeja A (com bolinhas de encaixe) | 1x | 70 × 69 × 19 | [bolinha_bandeja_A.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/bolinha_bandeja_A.stl) |
| Bandeja B (com covinhas de encaixe) | 1x | 70 × 69 × 19 | [bolinha_bandeja_B.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/bolinha_bandeja_B.stl) |
| Moldura em U | 2x | 80 × 31 × 32 | [bolinha_moldura_U.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/bolinha_moldura_U.stl) |
| Presilha | 4x | 12 × 11 × 20 | [bolinha_presilha.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/mantegueira/bolinha_presilha.stl) |

**Fazendo o molde:** como no copinho, uma metade por vez.

1. Encaixe as duas metades da moldura no degrau da bandeja e prenda com as presilhas.
2. Vede as emendas e passe desmoldante.
3. Despeje o gesso até a borda: ~90 g de gesso e ~60 ml de água por metade.
4. Depois de seco, as duas metades formam um bloco de ~6 × 6 × 6 cm, com um **funil** em cima. O funil sai pelo pescoço da bolinha.

**Colando a bolinha:**

1. **Encha:** junte as metades com elástico e encha de barbotina pelo funil, **completando até ela ficar maciça**. Como a bolinha é pequena, não escorra.
2. **Desenforme:** quando firmar, abra as metades e corte o funil rente ao pescoço. A face plana do pescoço é a que cola na tampa.
3. **Cole na tampa:** com a tampa e a bolinha em **ponto de couro**:
    1. Risque o pescoço e o anel marcado no topo da tampa.
    2. Passe barbotina nas duas superfícies.
    3. Encaixe a bolinha dentro do anel e alise a emenda com pincel úmido.
4. **Secagem:** seque devagar, coberta com plástico, para a bolinha não descolar.

## Outras medidas

```bash
python3 gerar_mantegueira.py --manteiga-comprimento 110 --manteiga-largura 70   # outro tablete
python3 gerar_mantegueira.py --folga-lado 8 --folga-topo 10                      # mais folga
python3 gerar_mantegueira.py --aumento 15                                        # outra retração
python3 gerar_mantegueira.py --bolinha 24 --pescoco 12                          # bolinha maior
python3 gerar_mantegueira.py --help
```
