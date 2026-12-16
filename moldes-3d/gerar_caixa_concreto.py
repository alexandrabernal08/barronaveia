#!/usr/bin/env python3
"""
Fôrma EM PARTES para CAIXA VAZADA DE CONCRETO — Barro na Veia
=============================================================

Caixa quadrada aberta em cima e embaixo, como as caixas de concreto pré-moldado:
  30 x 30 x 30 cm POR FORA, parede de 2 cm na borda de cima. Concreto não
  encolhe: a caixa sai com a medida da fôrma.

A fôrma é toda impressa em peças que cabem na Ender 3 V3 KE (220 x 220 x 240):

  stl/caixa_concreto/
  * externa_canto.stl       7x  canto em L da fôrma de fora (2 andares x 4 cantos)
  * externa_canto_logo.stl  1x  o mesmo canto, com o logo em relevo por fora
  * miolo_baixo.stl         4x  canto em L do miolo, andar de baixo
  * miolo_cima.stl          4x  canto em L do miolo, andar de cima
  * base_canto.stl          4x  canto da base, com o ressalto que separa fôrma e miolo
  * travessa_topo.stl       8x  travessas de cima: seguram a distância fôrma–miolo

As peças se juntam pelas abas com parafusos M5 x 20 + porca (borboleta é prático).
O miolo tem SAÍDA (fica um pouco mais largo em cima, padrão 1°): depois que o
concreto pega, ele sai inteiro puxado para cima. Por fora a caixa fica reta: a
fôrma externa é desaparafusada e sai pelos lados.

    python3 gerar_caixa_concreto.py --montagem
    python3 gerar_caixa_concreto.py --lado 400 --altura 300 --parede 25
"""

from __future__ import annotations

import argparse
import math
import os

import numpy as np
from manifold3d import CrossSection, Manifold

from gerar_moldes import para_trimesh
from marca import relevo_local


def ret(x0, y0, x1, y1) -> CrossSection:
    return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))


def L(a0: float, a1: float, comp: float) -> CrossSection:
    """Faixa em L do quadrante +x+y: entre as distâncias a0 e a1 do centro,
    indo de 0 até `comp` em cada perna."""
    return ret(0, a0, comp, a1) + ret(a0, 0, a1, comp)


class Forma:
    def __init__(self, a):
        self.a = a
        self.S = a.lado / 2                      # face de fora da caixa
        self.H = a.altura
        self.t = a.espessura_forma
        self.aba = a.aba
        self.e = a.espessura_aba
        self.base = a.espessura_base
        self.ress = a.ressalto
        self.z_caixa = self.base + self.ress     # fundo da caixa (sobre o ressalto)
        self.h_andar = (self.H + self.ress) / 2  # altura de cada andar
        self.z0 = self.base                      # pé das paredes
        self.z_topo = self.z0 + 2 * self.h_andar
        self.tg = math.tan(math.radians(a.saida))
        self.furo = a.furo / 2

    # meia-largura interna da caixa (face do miolo) em cada altura
    def s(self, z: float) -> float:
        return self.S - self.a.parede + (z - self.z_topo) * self.tg

    def furos_h(self, raio: float, z0: float, z1: float, esc: float = 1.0) -> Manifold:
        """Furos verticais nas abas de cima/baixo: 2 por perna."""
        m = Manifold()
        for t in self.a.pos_furos:
            for x, y in ((t * esc, raio), (raio, t * esc)):
                m += Manifold.cylinder(z1 - z0 + 2, self.furo, self.furo, 32).translate((x, y, z0 - 1))
        return m

    def furos_v(self, raio: float, z0: float) -> Manifold:
        """Furos horizontais nas abas das emendas do meio das faces."""
        m = Manifold()
        for dz in (25.0, self.h_andar / 2, self.h_andar - 25.0):
            c = Manifold.cylinder(self.e + 2, self.furo, self.furo, 32)
            m += c.rotate((0, 90, 0)).translate((-1, raio, z0 + dz))
            m += c.rotate((-90, 0, 0)).translate((raio, -1, z0 + dz))
        return m

    # ------------------------------------------------------------------
    def externa(self, logo: bool = False) -> Manifold:
        S, t, aba, e, h = self.S, self.t, self.aba, self.e, self.h_andar
        fora = S + t
        parede = L(S, fora, fora).extrude(h)
        abas = L(fora, fora + aba, fora + aba)
        m = parede + abas.extrude(e) + abas.extrude(e).translate((0, 0, h - e))
        m += (ret(0, fora, e, fora + aba) + ret(fora, 0, fora + aba, e)).extrude(h)   # emendas
        rf = fora + aba / 2
        m -= self.furos_h(rf, 0, h) + self.furos_v(rf, 0)
        if logo:
            d = self.a.logo_profundidade
            rel, alt, _ = relevo_local(self.a.logo_largura, d)
            rel = rel.mirror((1, 0, 0))            # lê certo olhando de fora
            xc = (e + fora) / 2 + 3
            T = np.array([[1, 0, 0, xc], [0, 0, -1, fora + d], [0, 1, 0, h / 2]], dtype=np.float64)
            m += rel.transform(T)
        return m

    def miolo(self, andar: int) -> Manifold:
        """Canto do miolo (com saída). andar 0 = de baixo, 1 = de cima. z local a partir de 0."""
        t, aba, e, h = self.t, self.aba, self.e, self.h_andar
        za = self.z0 + andar * h
        s0, s1 = self.s(za), self.s(za + h)
        ref = self.S - self.a.parede              # perfil desenhado na medida do topo
        perfil = L(ref - t, ref, ref)
        perfil += ret(0, ref - t - aba, e, ref - t) + ret(ref - t - aba, 0, ref - t, e)
        k0, k1 = s0 / ref, s1 / ref
        m = perfil.extrude(h, scale_top=(k1 / k0, k1 / k0)).scale((k0, k0, 1))
        abas = L(ref - t - aba, ref - t, ref - t)
        for zz, kk in ((0.0, k0), (h - e, k1)):
            m += abas.extrude(e).scale((kk, kk, 1)).translate((0, 0, zz))
        rf = ref - t - aba / 2
        for zz, kk in ((0.0, k0), (h - e, k1)):
            m -= self.furos_h(rf * kk, zz, zz + e, esc=kk)
        m -= self.furos_v(rf * (k0 + k1) / 2, 0)
        return m

    def base_canto(self) -> Manifold:
        S, t, aba, e = self.S, self.t, self.aba, self.e
        fora = S + t + aba + 3
        s_pe = self.s(self.z0)
        dentro = s_pe - t - aba - 3
        m = L(dentro, fora, fora).extrude(self.base)
        f = 0.3                                    # folga para as paredes encaixarem
        m += L(s_pe + f, S - f, S - f).extrude(self.ress).translate((0, 0, self.base))
        ref = self.S - self.a.parede
        k0 = s_pe / ref
        m -= self.furos_h(S + t + aba / 2, 0, self.base)
        m -= self.furos_h((ref - t - aba / 2) * k0, 0, self.base, esc=k0)
        return m

    def travessa(self) -> Manifold:
        """Barrinha radial apoiada nas abas de cima (fôrma + miolo), com 2 furos."""
        S, t, aba, e = self.S, self.t, self.aba, self.e
        ref = self.S - self.a.parede
        r_in = ref - t - aba / 2                   # no topo, escala = 1
        r_out = S + t + aba / 2
        w = 16.0
        m = ret(-w / 2, r_in - 9, w / 2, r_out + 9).extrude(e)
        for r in (r_in, r_out):
            m -= Manifold.cylinder(e + 2, self.furo, self.furo, 32).translate((0, r, -1))
        return m.translate((0, -(r_in + r_out) / 2, 0))

    # montagem (para conferir e para as imagens)
    def montagem(self, explodida: float = 0.0) -> dict[str, Manifold]:
        h = self.h_andar
        rot = lambda m, q: m.rotate((0, 0, 90 * q))
        out: dict[str, Manifold] = {"base": Manifold(), "externa": Manifold(), "miolo": Manifold(),
                                    "travessa": Manifold()}
        ext, mb, mc, bc = self.externa(), self.miolo(0), self.miolo(1), self.base_canto()
        for q in range(4):
            d = explodida
            dx, dy = [(1, 1), (-1, 1), (-1, -1), (1, -1)][q]
            out["base"] += rot(bc, q)
            for andar in (0, 1):
                z = self.z0 + andar * h
                out["externa"] += rot(ext, q).translate((dx * d, dy * d, z + andar * d))
            out["miolo"] += rot(mb, q).translate((0, 0, self.z0 + 2.2 * d))
            out["miolo"] += rot(mc, q).translate((0, 0, self.z0 + h + 3.4 * d))
        tr = self.travessa()
        ref = self.S - self.a.parede
        rc = ((ref - self.t - self.aba / 2) + (self.S + self.t + self.aba / 2)) / 2
        for q in range(4):
            for tpos in self.a.pos_furos:
                out["travessa"] += rot(tr.translate((tpos, rc, self.z_topo + 4.4 * explodida)), q)
        return out

    def caixa(self) -> Manifold:
        S, z0, z1 = self.S, self.z_caixa, self.z_topo
        fora = ret(-S, -S, S, S).extrude(z1 - z0)
        ref = self.S - self.a.parede
        k0 = self.s(z0) / ref
        dentro = ret(-ref, -ref, ref, ref).extrude(z1 - z0 + 0.02, scale_top=(1 / k0, 1 / k0)).scale((k0, k0, 1))
        return (fora - dentro.translate((0, 0, -0.01))).translate((0, 0, z0))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lado", type=float, default=300.0, help="medida de fora da caixa (mm)")
    ap.add_argument("--altura", type=float, default=300.0)
    ap.add_argument("--parede", type=float, default=20.0, help="parede da caixa na borda de cima (mm)")
    ap.add_argument("--saida", type=float, default=1.0, help="saída do miolo (graus)")
    ap.add_argument("--espessura-forma", type=float, default=4.0)
    ap.add_argument("--aba", type=float, default=15.0)
    ap.add_argument("--espessura-aba", type=float, default=5.0)
    ap.add_argument("--espessura-base", type=float, default=5.0)
    ap.add_argument("--ressalto", type=float, default=4.0)
    ap.add_argument("--furo", type=float, default=5.5, help="Ø dos furos (M5)")
    ap.add_argument("--logo-largura", type=float, default=100.0)
    ap.add_argument("--logo-profundidade", type=float, default=1.0)
    ap.add_argument("--montagem", action="store_true", help="exporta a montagem e a caixa, para conferir")
    raiz = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--pasta", default=os.path.join(raiz, "stl", "caixa_concreto"))
    a = ap.parse_args()
    a.pos_furos = (0.27 * a.lado / 2 + 0.0, 0.67 * a.lado / 2)
    os.makedirs(a.pasta, exist_ok=True)
    F = Forma(a)

    pecas = {"externa_canto": F.externa(), "externa_canto_logo": F.externa(logo=True),
             "miolo_baixo": F.miolo(0), "miolo_cima": F.miolo(1),
             "base_canto": F.base_canto(), "travessa_topo": F.travessa()}
    if a.montagem:
        for nome, m in F.montagem().items():
            pecas[f"_montagem_{nome}"] = m
        for nome, m in F.montagem(explodida=60).items():
            pecas[f"_explodida_{nome}"] = m
        pecas["_caixa_conferencia"] = F.caixa()
    print("[caixa de concreto]")
    for nome, m in pecas.items():
        tm = para_trimesh(m)
        if not nome.startswith("_"):
            assert tm.is_watertight, f"{nome} não está fechado"
            assert max(tm.extents[:2]) <= 220 and tm.extents[2] <= 240, f"{nome} não cabe na impressora"
        tm.export(os.path.join(a.pasta, f"{nome}.stl"))
        dx, dy, dz = tm.extents
        if not nome.startswith("_"):
            print(f"  {nome:22s} {dx:6.1f} x {dy:6.1f} x {dz:5.1f} mm   volume {tm.volume/1000:5.0f} cm³")
    cx = F.caixa()
    v = cx.volume() / 1e6
    p_pe = F.S - F.s(F.z_caixa)
    print(f"  Caixa: {a.lado:.0f} x {a.lado:.0f} x {a.altura:.0f} mm por fora · parede {F.S - F.s(F.z_topo):.1f} mm em cima,"
          f" {p_pe:.1f} mm embaixo")
    print(f"  Concreto: {v:.2f} L (~{v*2.2:.1f} kg)")


if __name__ == "__main__":
    main()
