#!/usr/bin/env python3
"""
Molde de PRENSAGEM para PRATO RALADOR (alho/gengibre) — Barro na Veia
=====================================================================

Prato raso de Ø 18 cm (PEÇA CRUA, como sai do molde), com um "poço" no meio
cheio de dentinhos em pirâmide (o ralador). Os dentes ficam na face de CIMA,
que a barbotina não copia — por isso é molde de PRENSAGEM (placa de argila):

  * FÊMEA (embaixo): copia a face de baixo do prato.
  * MACHO (em cima): copia a face de cima, com os FURINHOS que formam os dentes.

As duas matrizes têm a MESMA base de encaixe do copo: use as PAREDES DO COPO
(anel de 4 partes + presilhas) que já estão impressas. Os dois blocos de gesso
saem com Ø 20 cm e se alinham pela lateral.

  stl/ralador/
  * matriz_femea.stl   -> o prato de cabeça para baixo sobre a base do copo
  * matriz_macho.stl   -> base do copo com o rebaixo do prato e os dentes em relevo

    python3 gerar_ralador.py --peca
    python3 gerar_ralador.py --diametro 160 --dente-altura 3
"""

from __future__ import annotations

import argparse
import math
import os

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold
from shapely.geometry import LineString, Polygon, box

import gerar_copo as gc
from gerar_moldes import para_trimesh, receita


def perfil_topo(D: float, H: float, poco: float, fundo: float, degrau: float, aba: float) -> np.ndarray:
    """Face de CIMA do prato (r, z): poço plano no meio, parede curtinha, aba subindo até a borda."""
    R_topo = D / 2 - aba
    r1, r2 = poco / 2, poco / 2 + 6.0
    pts = [(0.0, fundo), (r1, fundo)]
    for u in np.linspace(0, 1, 16)[1:]:                          # parede do poço (suave)
        pts.append((r1 + (r2 - r1) * u, fundo + degrau * (0.5 - 0.5 * math.cos(math.pi * u))))
    for u in np.linspace(0, 1, 40)[1:]:                          # aba subindo até a borda
        pts.append((r2 + (R_topo - r2) * u, fundo + degrau + (H - fundo - degrau) * u ** 1.5))
    pts.append((D / 2, H))                                       # topo da borda (plano)
    return np.array(pts)


def regioes(a) -> tuple[Polygon, Polygon, Polygon]:
    """(prato, ar acima do prato, sólido de fora) no plano (r, z)."""
    topo = perfil_topo(a.diametro, a.altura, a.poco, a.espessura, a.degrau_poco, a.aba)
    R, H, t = a.diametro / 2, a.altura, a.espessura
    linha = LineString(topo[:-1])
    casca = linha.buffer(t, single_sided=True, cap_style=2, join_style=1)    # lado de baixo da curva
    if casca.area < 1 or casca.centroid.y > linha.centroid.y:
        casca = linha.buffer(-t, single_sided=True, cap_style=2, join_style=1)
    prato = casca.union(box(topo[-2][0] - 0.01, H - t, R, H))
    prato = prato.intersection(box(0, 0, R, H)).buffer(0)
    # pé plano: o fundo de baixo não passa de z = 0
    ar = Polygon(np.r_[topo, [[R, H + 0.001], [0, H + 0.001]]]).buffer(0).intersection(box(0, 0, R, H + 1))
    fora = prato.union(ar).intersection(box(0, 0, R, H))           # tudo do fundo até a borda
    return prato, ar.intersection(box(0, 0, R, H)), fora


def rz(poly: Polygon) -> np.ndarray:
    poly = max(getattr(poly, "geoms", [poly]), key=lambda g: g.area)
    xy = np.asarray(poly.exterior.coords)[:-1]
    xy[:, 0] = np.maximum(xy[:, 0], 0.0)
    if not Polygon(xy).exterior.is_ccw:
        xy = xy[::-1]
    return xy


def gira(poly: Polygon, seg: int = 256) -> Manifold:
    return Manifold.revolve(CrossSection([rz(poly)]), seg)


def dentes(a, pe: float = 0.0) -> Manifold:
    """Pirâmides de base quadrada em anéis concêntricos (como os raladores de cerâmica)."""
    b, h, p = a.dente_base, a.dente_altura, a.dente_passo
    pts = np.array([[-b / 2, -b / 2, 0], [b / 2, -b / 2, 0], [b / 2, b / 2, 0], [-b / 2, b / 2, 0], [0, 0, h]])
    if pe > 0:                                   # "raiz" que entra no fundo: dente grudado, sem face coplanar
        pts = np.r_[pts, [[x, y, -pe] for x, y, _ in pts[:4]]]
    pir = Manifold.hull_points(pts)
    lista = [pir]
    r = p
    anel = 0
    while r <= a.poco / 2 - b * 0.9:
        n = max(6, int(round(2 * math.pi * r / p)))
        desl = (anel % 2) * 0.5                                  # anéis alternados: padrão em espiral
        for i in range(n):
            ang = 2 * math.pi * (i + desl) / n
            lista.append(pir.rotate((0, 0, math.degrees(ang) + 45)).translate((r * math.cos(ang), r * math.sin(ang), 0)))
        r += p
        anel += 1
    return Manifold.batch_boolean(lista, __import__("manifold3d").OpType.Add), len(lista)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--diametro", type=float, default=180.0)
    ap.add_argument("--altura", type=float, default=18.0, help="altura total do prato (mm)")
    ap.add_argument("--espessura", type=float, default=6.0, help="espessura da placa de argila (mm)")
    ap.add_argument("--poco", type=float, default=100.0, help="Ø do poço do ralador (mm)")
    ap.add_argument("--degrau-poco", type=float, default=4.0)
    ap.add_argument("--aba", type=float, default=6.0, help="largura do topo plano da borda (mm)")
    ap.add_argument("--dente-base", type=float, default=5.0)
    ap.add_argument("--dente-altura", type=float, default=4.5)
    ap.add_argument("--dente-passo", type=float, default=7.0)
    ap.add_argument("--peca", action="store_true")
    raiz = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--saida", default=os.path.join(raiz, "stl", "ralador"))
    a = ap.parse_args()
    os.makedirs(a.saida, exist_ok=True)

    copo = gc.ParamsCopo()
    gcopo = gc.geometria(copo)
    R_anel, folga, parede = gcopo["R_in"], copo.folga, copo.parede
    assert a.diametro / 2 + 6 <= R_anel, "prato grande demais para as paredes do copo"
    H, eb, pl = a.altura, copo.espessura_base, copo.altura_plug

    prato, ar, fora = regioes(a)
    dts, n_dentes = dentes(a)
    z_poco = a.espessura                                         # chão do poço (face de cima)

    def base(espessura: float) -> Manifold:
        disco = CrossSection.circle(R_anel + parede + 3, 256).extrude(espessura)
        plug = CrossSection.circle(R_anel - folga, 256).extrude(pl + 0.01).translate((0, 0, espessura))
        return disco + plug

    # FÊMEA: prato "cheio" (do fundo até a borda) de cabeça para baixo sobre a base do copo
    zp = eb + pl
    femea = base(eb) + gira(fora).mirror((0, 0, 1)).translate((0, 0, zp + H))
    # MACHO: base mais alta, com o rebaixo do "ar" acima do prato e os dentes em relevo no chão do poço
    eb_m = eb + H                                                # dá espaço para o rebaixo
    zpm = eb_m + pl                                              # plano de partição
    # o rebaixo passa 2 mm acima da face (abre de verdade, sem película) e os dentes
    # entram 0,4 mm no fundo (ficam grudados, um corpo só)
    ar_aberto = ar.union(box(0, H - 0.5, a.diametro / 2, H + 2))
    dts_m, _ = dentes(a, pe=0.6)
    macho = base(eb_m) - gira(ar_aberto).translate((0, 0, zpm - H)) + dts_m.translate((0, 0, zpm - H + z_poco))

    pecas = {"matriz_femea": femea, "matriz_macho": macho}
    if a.peca:
        pecas["peca_ralador_conferencia"] = gira(prato) + dts.translate((0, 0, z_poco))
    print("[prato ralador]")
    for nome, m in pecas.items():
        tm = para_trimesh(m)
        assert tm.is_watertight, f"{nome} não está fechado"
        tm.export(os.path.join(a.saida, f"{nome}.stl"))
        dx, dy, dz = tm.extents
        print(f"  {nome:26s} {dx:6.1f} x {dy:6.1f} x {dz:5.1f} mm")

    # gesso: fêmea cobre o prato com 25 mm; macho com 30 mm acima do plano de partição
    z_f = zp + H + 25
    v_f = (CrossSection.circle(R_anel, 256).extrude(z_f - zp).translate((0, 0, zp)) - femea).volume() / 1000
    z_m = zpm + 30
    v_m = CrossSection.circle(R_anel, 256).extrude(z_m - zpm).volume() / 1000 + gira(ar).volume() / 1000
    print(f"  Prato cru: Ø {a.diametro:.0f} x {H:.0f} mm · poço Ø {a.poco:.0f} com {n_dentes} dentes "
          f"({a.dente_base:g} x {a.dente_altura:g} mm)")
    for nome, z, v in (("fêmea", z_f, v_f), ("macho", z_m, v_m)):
        g, w = receita(v)
        print(f"  Molde {nome}: encher até {z:.0f} mm da mesa · ~{g/1000:.2f} kg de gesso + {w/1000:.2f} L de água")


if __name__ == "__main__":
    main()
