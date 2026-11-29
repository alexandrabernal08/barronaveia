#!/usr/bin/env python3
"""
Moldes de gesso para AÇUCAREIRO (combina com a mantegueira) — Barro na Veia
==========================================================================

  * POTE  — mais largo embaixo (forma de sino) e mais estreito na boca: a peça
            prenderia num molde inteiriço, então o molde é de 2 PARTES (como o
            do copinho), dividido pelo eixo.
  * TAMPA — cúpula aberta embaixo, apoiada sobre a borda do pote: molde de
            1 PEÇA (como o do copo), com um anel marcado no topo.
  * BOLINHA — o puxador usa o MESMO molde da bolinha da mantegueira.

Medidas da peça PRONTA (queimada); os moldes saem 20% maiores (retração).

    python3 gerar_acucareiro.py --peca
"""

from __future__ import annotations

import argparse
import math
import os

import numpy as np
from manifold3d import CrossSection, Manifold

import gerar_copinho as gcp
import gerar_copo as gc
from gerar_moldes import Params as ParamsPrato, para_trimesh, presilha, receita

# Pote, peça PRONTA: (altura cm, raio externo cm) do apoio até a boca.
# Fundo arredondado, mais largo embaixo (Ø 9,5 cm) e boca com Ø 8,0 cm.
PERFIL_POTE_CM = [
    (0.00, 3.55), (0.15, 4.05), (0.45, 4.45), (0.90, 4.68), (1.40, 4.75), (2.50, 4.70),
    (4.00, 4.52), (5.50, 4.32), (7.00, 4.12), (8.00, 4.00),
]
TAMPA_ALTURA = 22.0     # mm, cúpula (sem a bolinha)
AUMENTO = 20.0


def pote(peca: bool, saida: str) -> dict:
    gcp.PERFIL_CM = PERFIL_POTE_CM
    p = gcp.ParamsCopinho(aumento=AUMENTO, covinha=False, logo_largura=46.0)
    d = gcp.dimensoes(p)
    pecas = {"pote_bandeja_A": gcp.bandeja(p, "A"), "pote_bandeja_B": gcp.bandeja(p, "B")}
    pecas["pote_moldura_U"], _ = gcp.moldura_u(p, logo=False)
    pecas["pote_moldura_U_logo"], _ = gcp.moldura_u(p, logo=True)
    pecas["pote_presilha"] = presilha(ParamsPrato(parede=p.parede, aba_presilha=p.aba_presilha))
    pecas["pote_pino"] = gcp.pino(p, "A")
    if peca:
        pecas["peca_pote_conferencia"] = gcp.copinho(p, False, so_peca=True)
    bloco = Manifold.cube((2 * d["meia"], d["v1"] - d["v0"], d["esp"])).translate((-d["meia"], d["v0"], 0))
    v = (bloco - gcp.copinho(p, False)).volume() / 1000.0
    return dict(pecas=pecas, gesso=v, bloco=(2 * d["esp"], 2 * d["meia"], d["v1"] - d["v0"]),
                rmax=d["rmax"], k=gcp.escala(p))


def perfil_tampa(p: gc.ParamsCopo, n: int = 120) -> list[tuple[float, float]]:
    """Cúpula (quarto de elipse) 'de cabeça para baixo': h = 0 no topo, boca em h = H."""
    k = gc.escala(p)
    a, b = p.boca / 2 * k, p.altura * k
    pts = [(0.0, 0.0)]
    for t in np.linspace(0, np.pi / 2, n)[1:]:
        pts.append((a * math.sin(t), b * (1 - math.cos(t))))
    return pts


def marca(r: float) -> Manifold:
    anel = CrossSection.circle(r + 0.6, 96) - CrossSection.circle(r - 0.6, 96)
    return anel.extrude(1.4).translate((0, 0, -0.7))


def tampa(peca: bool) -> dict:
    gc.perfil_copo = perfil_tampa
    p = gc.ParamsCopo()
    p.boca = 2 * PERFIL_POTE_CM[-1][1] * 10          # a tampa assenta na boca do pote
    p.altura = TAMPA_ALTURA
    p.retracao = 100 * (1 - 1 / (1 + AUMENTO / 100))  # mesmo aumento de 20%
    p.altura_pe = 0.0
    p.logo_largura = 46.0
    g = gc.geometria(p)
    k = gc.escala(p)
    m = gc.matriz_copo(p) - marca(11.0 / 2 * k).translate((0, 0, g["z_topo"]))
    pecas = {"tampa_matriz": m, "tampa_anel_quarto": gc.anel_copo(p)}
    pecas["tampa_anel_quarto_logo"], _ = gc.anel_copo_logo(p)
    pecas["tampa_presilha"] = presilha(ParamsPrato(parede=p.parede, aba_presilha=p.aba_presilha))
    pecas["tampa_pino"] = gc.pino(p)
    if peca:
        from shapely.geometry import Polygon
        pf = np.array(perfil_tampa(p) + [(0.0, g["H"])])
        dentro = Polygon(pf).buffer(-4.0, join_style=1).union(
            Polygon([(0, g["H"] - 5), (g["Rb"] - 4, g["H"] - 5), (g["Rb"] - 4, g["H"] + 5), (0, g["H"] + 5)])).union(
            Polygon([(-1, 4.0), (5, 4.0), (5, g["H"] + 5), (-1, g["H"] + 5)]))
        sol = gc.revolve(pf, p.segmentos) - gc.revolve(gc.poligono_rz(dentro), p.segmentos)
        pecas["peca_tampa_conferencia"] = sol.mirror((0, 0, 1)) - marca(11.0 / 2 * k).translate((0, 0, 0))
    zt = p.espessura_base + g["altura_anel"]
    cil = CrossSection.circle(g["R_in"], p.segmentos).extrude(zt - g["z_plug"]).translate((0, 0, g["z_plug"]))
    v = (cil - gc.revolve(gc.perfil_matriz(p), p.segmentos)).volume() / 1000.0
    return dict(pecas=pecas, gesso=v, bloco=(2 * g["R_in"], zt - g["z_plug"]), k=k)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    raiz = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--saida", default=os.path.join(raiz, "stl", "acucareiro"))
    ap.add_argument("--peca", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)
    P, T = pote(a.peca, a.saida), tampa(a.peca)
    print("[açucareiro]")
    for nome, m in {**P["pecas"], **T["pecas"]}.items():
        tm = para_trimesh(m)
        assert tm.is_watertight, f"{nome} não está fechado"
        tm.export(os.path.join(a.saida, f"{nome}.stl"))
        dx, dy, dz = tm.extents
        print(f"  {nome:26s} {dx:6.1f} x {dy:6.1f} x {dz:5.1f} mm")
    k = P["k"]
    print(f"  Pote pronto: altura 80 mm, Ø máx 95 mm, boca Ø 80 mm · cru: altura {80*k:.0f}, Ø {2*P['rmax']:.0f}")
    print(f"  Tampa pronta: Ø 80 x {TAMPA_ALTURA:.0f} mm + bolinha Ø 20 (molde da mantegueira)")
    g, w = receita(P["gesso"])
    print(f"  Pote: bloco {P['bloco'][0]} x {P['bloco'][1]} x {P['bloco'][2]:.0f} mm · POR METADE ~{g/1000:.2f} kg gesso + {w/1000:.2f} L água")
    g, w = receita(T["gesso"])
    print(f"  Tampa: bloco Ø {T['bloco'][0]} x {T['bloco'][1]:.0f} mm · ~{g/1000:.2f} kg gesso + {w/1000:.2f} L água")


if __name__ == "__main__":
    main()
