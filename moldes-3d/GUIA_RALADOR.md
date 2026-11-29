# Guia do prato ralador: molde de prensagem

*Escola de cerâmica Barro na Veia*

Prato raso de **Ø 18 cm (peça crua)**, com um **poço ralador** no meio, cheio de dentes em pirâmide, altos e pontudos, para ralar alho e gengibre. Fica com uns **16 cm** depois de queimado.

![O prato ralador](imagens/ralador_peca.png)

## Por que prensagem (e não barbotina)

Os dentes ficam na **face de cima** do prato. Na barbotina, o molde só copia a face de fora, e a de dentro fica lisa. Por isso o ralador é feito por **prensagem**: uma **placa de argila de 6 mm** é apertada entre duas peças de gesso.

- **Fêmea (embaixo):** copia a face de baixo do prato.
- **Macho (em cima):** copia a face de cima, já com os **133 furinhos** que formam os dentes (pirâmides de **5 × 5 mm e 4,5 mm de altura**, a cada 7 mm).

![Os dentes de perto](imagens/ralador_dentes.png)

![Corte do molde: fêmea, argila e macho](imagens/ralador_corte.png)

## Peças para imprimir (pasta `stl/ralador/`)

| Peça | Imprimir | Tamanho (mm) | Link |
|---|---|---|---|
| Matriz da fêmea (o prato de cabeça para baixo) | 1x | 214 × 214 × 25 | [matriz_femea.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/ralador/matriz_femea.stl) |
| Matriz do macho (rebaixo do prato + dentes em relevo) | 1x | 214 × 214 × 25 | [matriz_macho.stl](https://github.com/alexandrabernal08/barronaveia/blob/claude/affectionate-fermat-465xq0/moldes-3d/stl/ralador/matriz_macho.stl) |
| Paredes e presilhas | — | **as do copo, já impressas** (4 quartos de anel + 12 presilhas) | — |

![Matriz do macho: rebaixo do prato com os dentes em relevo](imagens/ralador_macho.png)

As duas matrizes têm **a mesma base de encaixe do copo**. As paredes do copo encaixam e centralizam sozinhas.

**Impressão:**

- Imprima com camada de **0,12 mm**, para os dentes saírem com ponta.
- **Não lixe os dentes**, porque a lixa arredonda a ponta. Lixe só o resto da superfície do prato.
- Imprima com a base na mesa, sem suporte, e use as configurações da pasta `impressao/creality_print/`.

## Fazendo os dois moldes de gesso

Faça um molde por vez, usando as paredes do copo nos dois.

1. **Montagem:** encaixe o anel do copo na base da matriz e prenda com as presilhas. Vede as emendas por fora com argila.
2. **Desmoldante:** passe em tudo e **capriche no macho**: use pincel macio entre os dentes e tire o excesso, para não empoçar nos cantinhos.
3. **Gesso:** consistência 70. Marque a altura por dentro do anel antes de despejar.

    | Molde | Encher até (da mesa) | Gesso | Água |
    |---|---|---|---|
    | Fêmea | **5,0 cm** | ~1,0 kg | ~0,75 L |
    | Macho | **5,5 cm** | ~1,1 kg | ~0,8 L |

4. **Bolhas:** no macho, despeje **devagar pela lateral** e bata bem na mesa, para o gesso entrar em todos os dentes sem bolhas.
5. **Desmolde:** depois de firme, tire o anel e separe o gesso da matriz com cuidado. Se prender, dê batidinhas ou sopre ar na emenda.
6. **Secagem:** deixe os dois blocos secarem **7 dias**.

Os dois blocos saem com **Ø 20 cm**. Na hora de prensar, eles se alinham pela lateral, como duas latas iguais empilhadas.

## Prensando o prato

1. Abra uma placa de argila com **7–8 mm**, um pouco mais grossa que os 6 mm do molde, e maior que o prato.
2. Polvilhe um pouco de talco ou fécula na placa, do lado que vai encostar no macho. Isso ajuda os dentes a soltarem.
3. Coloque a placa sobre a **fêmea**.
4. Encaixe o **macho** por cima, alinhando as laterais, e **pressione por igual**. Pode subir em cima ou usar uma prensa, até os dois blocos se encostarem no plano de partição.
5. Tire o macho **na vertical**, sem girar, para não entortar os dentes.
6. Corte o excesso de argila na borda.
7. Espere chegar ao **ponto de couro** na fêmea e desenforme.
8. **Acabamento:** passe esponja só na borda. Não alise os dentes.

**Dica:** nos raladores de cerâmica, o esmalte vai **fino** sobre os dentes. Esmalte grosso arredonda as pontas e o ralador perde o corte.

## Outras medidas

```bash
python3 gerar_ralador.py --diametro 160 --poco 90            # prato menor
python3 gerar_ralador.py --dente-altura 5 --dente-passo 6    # dentes ainda mais altos e mais juntos
python3 gerar_ralador.py --espessura 7                       # placa mais grossa
```
