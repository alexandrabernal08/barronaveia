#!/usr/bin/env python3
"""
Molde de gesso de 1 PEÇA para MEIA ESFERA (bowl / cúpula) — Barro na Veia
=========================================================================

Meia esfera aberta, Ø 18 cm na PEÇA CRUA (como sai do molde), 9 cm de fundura.
A boca é a parte mais larga, então a peça sai por cima: molde inteiriço.

Por ser grande, a matriz NÃO tem a base larga do copo (não caberia na mesa de
22 cm): ela fica apoiada numa mesa lisa e o anel de 4 partes vai em volta,
como no molde do prato flor.

  stl/esfera/
  * matriz_esfera.stl   -> meia esfera de cabeça para baixo + reservatório + degrau
                           de corte. Oca, com tubo central para o pino.
  * anel_quarto.stl     -> 1/4 do anel de contenção (imprimir 3x)
  * anel_quarto_logo.stl-> 1/4 com o logo da escola (imprimir 1x)
  * presilha.stl        -> (imprimir 12x: 3 por emenda)
  * pino_desmolde.stl   -> tampa o canal de ar no polo (imprimir 2x)

    python3 gerar_esfera.py
    python3 gerar_esfera.py --diametro 150
    python3 gerar_esfera.py --retracao 12     # se o Ø for da peça QUEIMADA
    python3 gerar_esfera.py --base-plana 60   # achata o fundo para o bowl ficar em pé
"""

from __future__ import annotations

import argparse
import math
import os
from dataclasses import fields

import numpy as np

import gerar_copo as gc
from gerar_moldes import Params as ParamsPrato, para_trimesh, presilha, receita


def configura(diametro: float, retracao: float, base_plana: float) -> gc.ParamsCopo:
    p = gc.ParamsCopo()
    p.boca, p.altura, p.retracao = diametro, diametro / 2, retracao
    p.altura_pe = 0.0                       # sem pé: o pino vai no polo
    p.espessura_base, p.altura_plug = 0.0, 0.0   # sem base larga: a matriz fica na mesa
    p.altura_reservatorio = 20.0
    p.margem_gesso = 25.0
    p.logo_largura = 95.0
    p._base_plana = base_plana
    return p


def perfil_meia_esfera(p: gc.ParamsCopo, n: int = 160) -> list[tuple[float, float]]:
    """Contorno externo da meia esfera 'em pé' (polo embaixo), de r=0 até a boca."""
    k = gc.escala(p)
    Rs = p.boca / 2 * k
    rb = getattr(p, "_base_plana", 0.0) / 2 * k
    t0 = math.asin(min(rb / Rs, 0.99)) if rb > 0 else 0.0
    h0 = Rs * (1 - math.cos(t0))
    pts = [(0.0, 0.0)] + ([(rb, 0.0)] if rb > 0 else [])
    for t in np.linspace(t0, np.pi / 2, n)[1:]:
        pts.append((Rs * math.sin(t), Rs * (1 - math.cos(t)) - h0))
    return pts


def matriz(p: gc.ParamsCopo):
    from manifold3d import Manifold
    g = gc.geometria(p)
    corpo = gc.revolve(gc.perfil_matriz(p), p.segmentos).trim_by_plane((0, 0, 1), 0.0)
    oco = gc.revolve(gc.poligono_rz(gc.regiao_oca(p)), p.segmentos)
    m = corpo - oco
    # tubo central (do chão até o polo) + 3 nervuras, canal do pino e rebaixo da cabeça
    alto = g["z_centro"] + 1
    tubo = Manifold.cylinder(alto, 6.5, 6.5, 64) + Manifold.cylinder(18, 13, 13, 96)
    nerv = Manifold()
    for a in (90, 210, 330):
        nerv = nerv + Manifold.cube((g["R_in"], 2.0, alto)).translate((0, -1.0, 0)).rotate((0, 0, a))
    m = m + ((tubo + nerv) ^ oco)
    m = m - Manifold.cylinder(g["z_topo"] + 2, p.diametro_canal / 2, p.diametro_canal / 2, 48).translate((0, 0, -1))
    rc = p.diametro_cabeca_pino / 2 + 0.6
    return m - Manifold.cylinder(p.espessura_cabeca_pino + 2, rc, rc, 64).translate((0, 0, -1))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--diametro", type=float, default=180.0)
    ap.add_argument("--retracao", type=float, default=0.0)
    ap.add_argument("--base-plana", type=float, default=0.0, help="Ø do fundo achatado (mm); 0 = esfera pura")
    ap.add_argument("--logo", type=lambda s: s.lower() in ("1", "sim", "true", "s"), default=True)
    ap.add_argument("--peca", action="store_true", help="exporta também a peça, para conferir")
    raiz = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--saida", default=os.path.join(raiz, "stl", "esfera"))
    a = ap.parse_args()

    gc.perfil_copo = perfil_meia_esfera          # mesma engenharia do copo, outro formato
    p = configura(a.diametro, a.retracao, a.base_plana)
    p.logo = a.logo
    g = gc.geometria(p)
    os.makedirs(a.saida, exist_ok=True)

    pecas = {"matriz_esfera": matriz(p), "anel_quarto": gc.anel_copo(p)}
    if p.logo:
        pecas["anel_quarto_logo"], origem = gc.anel_copo_logo(p)
        print(f"  logo: {origem}")
    pecas["presilha"] = presilha(ParamsPrato(parede=p.parede, aba_presilha=p.aba_presilha))
    pecas["pino_desmolde"] = gc.pino(p)
    if a.peca:
        from manifold3d import CrossSection
        from shapely.geometry import Polygon
        pf = np.array(perfil_meia_esfera(p) + [(0.0, g["H"])])
        sol = gc.revolve(pf, p.segmentos)
        dentro = Polygon(pf).buffer(-4.0, join_style=1)
        dentro = dentro.union(Polygon([(0, g["H"] - 6), (g["Rb"] - 4, g["H"] - 6),
                                       (g["Rb"] - 4, g["H"] + 5), (0, g["H"] + 5)]))
        dentro = dentro.union(Polygon([(-1, 4.0), (6, 4.0), (6, g["H"] + 5), (-1, g["H"] + 5)]))   # sem haste no eixo
        xy = gc.poligono_rz(dentro)
        pecas["peca_esfera_conferencia"] = sol - gc.revolve(xy, p.segmentos)
    print("[meia esfera]")
    for nome, m in pecas.items():
        tm = para_trimesh(m)
        assert tm.is_watertight, f"{nome} não está fechado"
        tm.export(os.path.join(a.saida, f"{nome}.stl"))
        dx, dy, dz = tm.extents
        print(f"  {nome:24s} {dx:6.1f} x {dy:6.1f} x {dz:5.1f} mm")
    k = gc.escala(p)
    print(f"  Peça crua: Ø {2*g['Rb']:.0f} mm, fundura {g['H']:.0f} mm"
          + (f"  (queimada: Ø {a.diametro:g})" if a.retracao else ""))
    from manifold3d import CrossSection
    zt = g["altura_anel"]
    cil = CrossSection.circle(g["R_in"], p.segmentos).extrude(zt)
    v = (cil - gc.revolve(gc.perfil_matriz(p), p.segmentos).trim_by_plane((0, 0, 1), 0.0)).volume() / 1000.0
    gr, w = receita(v)
    print(f"  Bloco de gesso: Ø {2*g['R_in']} x {zt} mm")
    print(f"  Gesso: ~{v/1000:.2f} L de mistura -> {gr/1000:.2f} kg de gesso + {w/1000:.2f} L de água")


if __name__ == "__main__":
    main()
