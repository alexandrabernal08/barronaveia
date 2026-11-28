# Guia da meia esfera: molde de gesso para barbotina (1 peça)

*Escola de cerâmica Barro na Veia*

Meia esfera aberta, que pode virar **bowl ou cúpula**. A boca é a parte mais larga, então a peça sai do gesso por cima. O molde é **de uma peça só**, sem emenda.

| Medida (peça crua, como sai do molde) | |
|---|---|
| Diâmetro da boca | **18 cm** |
| Fundura | **9 cm** |
| Depois da queima (retração de ~12–15%) | ~15–16 cm de diâmetro |

![A meia esfera: por fora e por dentro](imagens/esfera_peca.png)

**Fundo redondo:** a peça é uma meia esfera pura, então como bowl ela balança. Para ela ficar em pé, gere o molde com o fundo achatado: `python3 gerar_esfera.py --base-plana 60` (fundo plano de 6 cm).

## Versão Ø 15 cm usando as paredes do copo

Se você **já imprimiu o molde do copo**, dá para reaproveitar as paredes dele (os 4 quartos de anel e as presilhas). Nesse caso:

- **Peça crua:** Ø **15 cm** × 7,5 cm de fundura (uns 13 cm depois de queimada). Com 18 cm, sobraria só 6 mm de gesso em volta da boca do molde.
- **Gesso em volta da boca:** ~2 cm.
- **Encaixe:** a matriz nova tem a **mesma base de encaixe do copo**. O anel encaixa e **centraliza sozinho**, sem precisar medir.

| Peça | Imprimir | Link |
|---|---|---|
| Matriz da meia esfera Ø 15 (base igual à do copo, 214 × 214 × 102 mm) | 1x | [matriz_esfera_15.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/esfera_anel_copo/matriz_esfera_15.stl) |
| Pino de desmoldagem (ou uma cavilha de 6 mm com 98 mm) | 2x | [pino_desmolde.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/esfera_anel_copo/pino_desmolde.stl) |
| Paredes e presilhas | — | **as do copo, já impressas** (3 quartos lisos + 1 com logo, 12 presilhas) |

![Matriz Ø 15 com as paredes do copo](imagens/esfera15_molde.png)

**Gesso:** encha até **15 cm de altura a partir da mesa**. Marque essa altura por dentro do anel com uma caneta. Assim o gesso cobre a meia esfera com folga e pega o logo inteiro. São ~**3,3 kg de gesso** e ~**2,3 L de água**. O resto (pino, vedação, desmoldante, desmolde com seringa, secagem e colagem) é igual ao copo e à versão de 18 cm abaixo.

## Versão Ø 18 cm: peças (pasta `stl/esfera/`)

![Matriz, anel e pino](imagens/esfera_molde.png)

| Peça | Imprimir | O que é | Tamanho (mm) | Link |
|---|---|---|---|---|
| Matriz | 1x | A meia esfera de cabeça para baixo, com **reservatório** de 2 cm e **degrau de corte**. É oca, com tubo central para o pino. | 188 × 188 × 110 | [matriz_esfera.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/esfera/matriz_esfera.stl) |
| 1/4 do anel | 3x | Parede de contenção (Ø interno 238 mm, 135 mm de altura), com sapata para aderir na mesa. | 133 × 133 × 135 | [anel_quarto.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/esfera/anel_quarto.stl) |
| 1/4 do anel com logo | 1x | O 4º quarto, com o **logo** em relevo por dentro. Ele fica gravado no gesso. | 133 × 133 × 135 | [anel_quarto_logo.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/esfera/anel_quarto_logo.stl) |
| Presilha | 12x | 3 por emenda. | 14 × 13 × 20 | [presilha.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/esfera/presilha.stl) |
| Pino de desmoldagem | 2x | Tampa o canal de ar no polo. No lugar dele, serve uma cavilha de 6 mm com 106 mm. | Ø 20 × 109 | [pino_desmolde.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/esfera/pino_desmolde.stl) |

Tudo cabe na Ender 3 V3 KE (mesa de 22 × 22 cm). Use as configurações do Creality Print da pasta `impressao/creality_print/`.

**Por que não tem base de encaixe:** como a peça é grande, uma base larga para o anel teria uns 25 cm e não caberia na impressora. Por isso a matriz fica apoiada numa **mesa lisa** (vidro ou fórmica) e o anel vai em volta, como no molde do prato flor.

**Impressão:**

- A matriz vai com a boca larga (o reservatório) na mesa, sem suportes. Use camada de 0,12–0,16 mm e **lixe bem** a meia esfera: a barbotina copia tudo.
- Passe uma broca de 6 mm no tubo central.

## Fazendo o molde de gesso

1. **Pino:** passe vaselina no pino e enfie-o por baixo no tubo central, até a ponta ficar rente ao polo da meia esfera.
2. **Matriz:** apoie a matriz numa mesa lisa e vede a junção com a mesa com um cordão fino de argila.
3. **Anel:** monte os 4 quartos (3 lisos e 1 com o logo) em volta. **Centralize:** a distância entre o anel e a borda do reservatório deve ser igual em toda a volta (~2,5 cm). Prenda com 3 presilhas por emenda.
4. **Vedação e desmoldante:** vede por fora as emendas e a junção do anel com a mesa. Passe desmoldante em tudo, inclusive nas letras do logo.
5. **Gesso:** consistência 70. São ~**4 kg de gesso** e ~**2,8 L de água**. O bloco é grande, então prepare duas massas em seguida se o balde não comportar.
    1. Despeje pela lateral até a borda do anel.
    2. Bata na mesa para subir as bolhas.
6. **Desmolde:**
    1. Espere esquentar e esfriar.
    2. Tire o anel e **vire o bloco**.
    3. Puxe o pino.
    4. Injete ar ou água com uma seringa de 60 ml de bico cateter no tubo central.
7. Chanfre as quinas e deixe secar **7–10 dias**, porque o bloco é grosso.

O bloco pronto tem **Ø 24 cm × 13,5 cm**. Ele é pesado, então manuseie com cuidado.

## Colando a meia esfera

1. **Encha:** barbotina de colagem (1,75–1,80 g/ml) até o topo do reservatório. Vá completando enquanto o nível baixa.
2. **Espere a parede formar:** 15–25 min para 5 mm. A peça é grande, então uma parede um pouco mais grossa dá mais firmeza.
3. **Escorra:** vire o molde de boca para baixo, apoiado em duas ripas, por 15 min.
4. **Corte:** quando o brilho sumir, corte a sobra seguindo o degrau.
5. **Desenforme:** espere a peça se soltar sozinha, porque ela retrai. Vire o molde sobre uma espuma. Na boca a parede é vertical, então espere o descolamento completo antes de virar.

## Outros tamanhos

```bash
python3 gerar_esfera.py --diametro 150            # meia esfera menor
python3 gerar_esfera.py --diametro 180 --retracao 13   # 18 cm na peça QUEIMADA
python3 gerar_esfera.py --base-plana 60           # fundo achatado (bowl que fica em pé)
```
