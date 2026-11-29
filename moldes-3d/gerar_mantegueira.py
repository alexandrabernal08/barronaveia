#!/usr/bin/env python3
"""
Moldes de gesso de 1 PEÇA para MANTEGUEIRA (tablete de 200 g) — Barro na Veia
============================================================================

Duas peças, cada uma com o seu molde de barbotina de uma peça só (as duas são
mais largas na abertura, então saem por cima):
  * TAMPA  — retangular de cantos redondos, topo abaulado e pegador (botão)
  * BASE   — bandeja retangular rasa com borda, onde a tampa se apoia por dentro

Medidas da peça PRONTA (queimada); o molde sai --aumento % maior (padrão 20%).
Tablete de 200 g considerado: 105 x 65 x 32 mm.

  stl/mantegueira/
  * matriz_tampa.stl, matriz_base.stl   -> matrizes ocas (vão na mesa lisa)
  * pino_tampa.stl, pino_base.stl       -> pinos do canal de ar
  * parede_longa.stl (1x) + parede_longa_logo.stl (1x) + parede_curta.stl (2x)
    -> moldura retangular que serve para OS DOIS moldes: as paredes curtas
       entram nos encaixes das longas; amarre com elástico/cinta por fora.

    python3 gerar_mantegueira.py --peca
    python3 gerar_mantegueira.py --manteiga-comprimento 110 --manteiga-largura 70
"""

from __future__ import annotations

import argparse
import math
import os
from dataclasses import dataclass, fields

import numpy as np
import trimesh
from manifold3d import CrossSection, Manifold, Mesh
from shapely.geometry import Point, Polygon, box

from gerar_moldes import loft, para_trimesh, raio_polar, receita
from marca import relevo_local


@dataclass
class ParamsMant:
    # manteiga (tablete de 200 g)
    manteiga_comprimento: float = 105.0
    manteiga_largura: float = 65.0
    manteiga_altura: float = 32.0
    # tampa (peça pronta)
    folga_lado: float = 6.0
    folga_topo: float = 8.0
    parede: float = 5.0
    raio_canto: float = 18.0        # cantos vistos de cima
    raio_topo: float = 16.0         # arredondado do topo (de lado)
    saida_tampa: float = 3.0        # graus
    # puxador em BOLINHA, feito num molde separado e colado na tampa
    bolinha: float = 20.0           # Ø da bolinha (peça pronta)
    pescoco: float = 11.0           # Ø do pescocinho que cola na tampa
    pescoco_altura: float = 4.0     # quanto o pescoço aparece abaixo da bolinha
    marca_raio: float = 5.5         # anel marcado no topo da tampa (onde colar)
    # base (peça pronta)
    folga_base: float = 3.0         # folga entre a tampa e a borda da base
    borda_altura: float = 14.0      # altura da borda acima do fundo
    fundo: float = 6.0
    saida_base: float = 8.0         # graus (borda abrindo para fora)
    raio_base_baixo: float = 4.0
    # molde
    aumento: float = 20.0
    altura_reservatorio: float = 20.0
    degrau_corte: float = 2.0
    saida_reservatorio: float = 5.0
    margem_gesso: float = 25.0
    casca: float = 3.5
    # moldura
    parede_longa: float = 6.0
    parede_curta: float = 4.0
    encaixe: float = 2.5
    folga_encaixe: float = 0.4
    sobra_ponta: float = 8.0
    # canal + pino
    diametro_canal: float = 6.2
    diametro_pino: float = 6.0
    diametro_cabeca_pino: float = 20.0
    espessura_cabeca_pino: float = 3.0
    saliencia_pino: float = 0.2
    # marca
    logo: bool = True
    logo_largura: float = 60.0
    logo_profundidade: float = 1.0
    logo_arquivo: str = ""


def k(p: ParamsMant) -> float:
    return 1.0 + p.aumento / 100.0


def retangulo(L: float, W: float, r: float) -> Polygon:
    r = max(min(r, L / 2 - 0.5, W / 2 - 0.5), 0.5)
    return box(-L / 2 + r, -W / 2 + r, L / 2 - r, W / 2 - r).buffer(r, resolution=32)


# --------------------------------------------------------------------------
# Peças (medidas da peça pronta * k = peça crua, como sai do molde)
# --------------------------------------------------------------------------
def tampa_dims(p: ParamsMant) -> dict:
    Li = p.manteiga_comprimento + 2 * p.folga_lado
    Wi = p.manteiga_largura + 2 * p.folga_lado
    Hi = p.manteiga_altura + p.folga_topo
    return dict(L=Li + 2 * p.parede, W=Wi + 2 * p.parede, H=Hi + p.parede)


def base_dims(p: ParamsMant) -> dict:
    t = tampa_dims(p)
    Lf = t["L"] + 2 * p.folga_base            # medida interna da borda (no fundo)
    Wf = t["W"] + 2 * p.folga_base
    return dict(L=Lf + 2 * p.parede, W=Wf + 2 * p.parede, H=p.fundo + p.borda_altura)


def camadas_tampa(p: ParamsMant, n: int = 40) -> list[tuple[float, Polygon]]:
    """(z, planta) da tampa, z = 0 na boca (embaixo) até o topo. Medidas cruas."""
    c = k(p)
    d = tampa_dims(p)
    L, W, H = d["L"] * c, d["W"] * c, d["H"] * c
    rt, rc = p.raio_topo * c, p.raio_canto * c
    dr = math.tan(math.radians(p.saida_tampa))
    z1 = H - rt
    out = []
    for z in np.r_[np.linspace(0, z1, 12), z1 + rt * np.sin(np.linspace(0, np.pi / 2, n))[1:]]:
        rec = dr * min(z, z1) + (rt - math.sqrt(max(rt * rt - (z - z1) ** 2, 0)) if z > z1 else 0.0)
        rec = min(rec, min(L, W) / 2 - 6)
        out.append((float(z), retangulo(L - 2 * rec, W - 2 * rec, rc - rec)))
    return out


def camadas_base(p: ParamsMant) -> list[tuple[float, Polygon]]:
    """(z, planta) da base, z = 0 no apoio até a borda. A borda abre para fora."""
    c = k(p)
    d = base_dims(p)
    L, W, H = d["L"] * c, d["W"] * c, d["H"] * c
    rb, rc = p.raio_base_baixo * c, (p.raio_canto + p.folga_base + p.parede) * c
    ds = math.tan(math.radians(p.saida_base))
    Lb, Wb = L - 2 * ds * H, W - 2 * ds * H   # medida embaixo
    out = []
    for z in np.r_[np.linspace(0, rb, 10), np.linspace(rb, H, 12)[1:]]:
        rec = (rb - math.sqrt(max(rb * rb - (rb - z) ** 2, 0))) if z < rb else 0.0
        cres = ds * z
        out.append((float(z), retangulo(Lb + 2 * cres - 2 * rec, Wb + 2 * cres - 2 * rec, rc - rec)))
    return out


def marca(p: ParamsMant) -> Manifold:
    """Anel raso no topo da tampa, do tamanho do pescoço da bolinha: mostra onde colar."""
    c = k(p)
    r = p.pescoco / 2 * c
    anel = CrossSection.circle(r + 0.6, 96) - CrossSection.circle(r - 0.6, 96)
    return anel.extrude(1.4).translate((0, 0, -0.7))


def botao(p: ParamsMant) -> Manifold:
    """Pegador: tronco de cone (mais fino em cima) com topo arredondado."""
    c = k(p)
    rb, rt, h = p.botao_base / 2 * c, p.botao_topo / 2 * c, p.botao_altura * c
    r = 3 * c
    pts = [(0, -4 * c), (rb + 2 * c, -4 * c), (rb, 0)]
    pts += [(rt - r + r * math.cos(a), h - r + r * math.sin(a)) for a in np.linspace(0, np.pi / 2, 12)]
    pts += [(0, h)]
    return Manifold.revolve(CrossSection([np.array(pts)]), 96)


def solido(camadas: list[tuple[float, Polygon]], z0: float = 0.0, inverte: bool = False, topo: float = 0.0) -> Manifold:
    th = np.linspace(-np.pi, np.pi, 480, endpoint=False)
    zs, rs = [], []
    for z, g in camadas:
        zs.append((topo - z) if inverte else z)
        rs.append(raio_polar(g.segmentize(0.5), th))
    if inverte:
        zs, rs = zs[::-1], rs[::-1]
    return loft([z + z0 for z in zs], rs, th)


def peca_tampa(p: ParamsMant, oca: bool = True) -> Manifold:
    cam = camadas_tampa(p)
    H = cam[-1][0]
    m = solido(cam) - marca(p).translate((0, 0, H))
    if oca:
        t = p.parede * k(p)
        inner = [(z, g.buffer(-t, join_style=1)) for z, g in cam if z < H - t]
        inner = [(-1.0, inner[0][1])] + inner
        m = m - solido(inner)
    return m


def peca_base(p: ParamsMant, oca: bool = True) -> Manifold:
    cam = camadas_base(p)
    m = solido(cam)
    if oca:
        t = p.parede * k(p)
        f = p.fundo * k(p)
        H = cam[-1][0]
        inner = [(z, g.buffer(-t, join_style=1)) for z, g in cam if z >= f]
        inner = inner + [(H + 1, inner[-1][1])]
        m = m - solido(inner)
    return m


# --------------------------------------------------------------------------
# Matrizes ("chapéu"): peça de cabeça para baixo + reservatório + degrau, oca
# --------------------------------------------------------------------------
def boca_embaixo(cam: list[tuple[float, Polygon]]) -> list[tuple[float, Polygon]]:
    """Vira as camadas para a abertura ficar em z = 0 (como a peça fica na matriz)."""
    H = cam[-1][0]
    return [(H - z, g) for z, g in cam[::-1]]


def matriz(p: ParamsMant, cam: list[tuple[float, Polygon]], extra: Manifold | None = None,
           altura_extra: float = 0.0) -> tuple[Manifold, float, Polygon]:
    """cam: camadas com a ABERTURA da peça em z = 0 (ela apoia no reservatório)."""
    S = p.altura_reservatorio
    H = cam[-1][0]
    boca = cam[0][1]
    res = [(0.0, boca.buffer(p.degrau_corte + S * math.tan(math.radians(p.saida_reservatorio)), join_style=1)),
           (S, boca.buffer(p.degrau_corte, join_style=1))]
    corpo_res = solido(res)
    corpo_peca = solido(cam, z0=S)
    m = corpo_res + corpo_peca
    topo = S + H
    if extra is not None:
        m = m + extra.translate((0, 0, topo))
        topo += altura_extra
    t = p.casca
    oco_res = solido([(-1.0, res[0][1].buffer(-t, join_style=1)), (S, res[1][1].buffer(-t, join_style=1))])
    oco_peca = [(z, g.buffer(-t, join_style=1)) for z, g in cam if z < H - t]
    oco = oco_res + solido(oco_peca, z0=S)
    m = m - oco
    # tubo central + 3 nervuras, canal do pino e rebaixo da cabeça
    alto = S + H - t + 0.5
    tubo = Manifold.cylinder(alto, 6.5, 6.5, 64) + Manifold.cylinder(18, 13, 13, 96)
    nerv = Manifold()
    for a in (0, 90, 180, 270):
        nerv = nerv + Manifold.cube((200, 2.0, alto)).translate((0, -1.0, 0)).rotate((0, 0, a))
    m = m + ((tubo + nerv) ^ oco)
    m = m - Manifold.cylinder(topo + 2, p.diametro_canal / 2, p.diametro_canal / 2, 48).translate((0, 0, -1))
    rc = p.diametro_cabeca_pino / 2 + 0.6
    m = m - Manifold.cylinder(p.espessura_cabeca_pino + 2, rc, rc, 64).translate((0, 0, -1))
    return m, topo, res[0][1]


def pino(p: ParamsMant, topo: float) -> Manifold:
    L = topo - (p.espessura_cabeca_pino + 1) + p.saliencia_pino
    cab = Manifold.cylinder(p.espessura_cabeca_pino, p.diametro_cabeca_pino / 2, p.diametro_cabeca_pino / 2, 96)
    r = p.diametro_pino / 2
    haste = Manifold.cylinder(L - 0.8, r, r, 48) + Manifold.cylinder(0.8, r, r - 0.5, 48).translate((0, 0, L - 0.8))
    return cab + haste.translate((0, 0, p.espessura_cabeca_pino))


# --------------------------------------------------------------------------
# Moldura retangular (serve para os dois moldes)
# --------------------------------------------------------------------------
def moldura(p: ParamsMant, pegadas: list[Polygon], alturas: list[float]):
    g = p.margem_gesso
    Li = math.ceil(max(pg.bounds[2] - pg.bounds[0] for pg in pegadas) + 2 * g)
    Wi = math.ceil(max(pg.bounds[3] - pg.bounds[1] for pg in pegadas) + 2 * g)
    Hf = math.ceil(max(alturas))
    tl, ts, e, fo = p.parede_longa, p.parede_curta, p.encaixe, p.folga_encaixe
    Ll = Li + 2 * ts + 2 * p.sobra_ponta
    longa = Manifold.cube((Ll, tl, Hf)).translate((-Ll / 2, Wi / 2, 0))
    for s in (-1, 1):
        x0 = Li / 2 - fo / 2 if s > 0 else -Li / 2 - ts - fo / 2
        longa = longa - Manifold.cube((ts + fo, e, Hf + 2)).translate((x0, Wi / 2 - 0.01, -1))
    curta = Manifold.cube((ts, Wi + 2 * e - fo, Hf)).translate((Li / 2, -(Wi + 2 * e - fo) / 2, 0))
    longa_logo, origem = longa, ""
    if p.logo:
        rel, alt, origem = relevo_local(p.logo_largura, p.logo_profundidade, virado=True,
                                        arquivo=p.logo_arquivo or None)
        zc = min(alturas) / 2 + 3                       # aparece nos dois blocos de gesso
        d = p.logo_profundidade
        T = np.array([[-1, 0, 0, 0], [0, 0, 1, Wi / 2 - d], [0, 1, 0, zc]], dtype=np.float64)
        longa_logo = longa + rel.transform(T)
    return dict(Li=Li, Wi=Wi, Hf=Hf, longa=longa, longa_logo=longa_logo, curta=curta, origem=origem)


# --------------------------------------------------------------------------
# Bolinha: molde pequeno de 2 partes (dividido pelo eixo), funil no pescoço
# --------------------------------------------------------------------------
def perfil_bolinha(p: ParamsMant, funil: bool = True) -> tuple[np.ndarray, float, float]:
    """(r, h): h = 0 na ponta da bolinha; o pescoço termina em hb (face que cola na tampa);
    depois dele, o funil por onde entra a barbotina."""
    c = k(p)
    Rb, rn = p.bolinha / 2 * c, p.pescoco / 2 * c
    h_enc = Rb + math.sqrt(Rb * Rb - rn * rn)              # onde a bolinha encontra o pescoço
    hb = h_enc + p.pescoco_altura * c
    pts = [(0.0, 0.0)]
    for a in np.linspace(-np.pi / 2, math.asin((h_enc - Rb) / Rb), 60)[1:]:
        pts.append((Rb * math.cos(a), Rb + Rb * math.sin(a)))
    pts.append((rn, hb))
    hf = hb
    if funil:
        hf = hb + 15.0
        pts += [(rn + 7.0, hf)]
    pts.append((0.0, hf))
    return np.array(pts), hb, hf


def bolinha_moldes(p: ParamsMant) -> dict:
    from gerar_moldes import Params as ParamsPrato, presilha
    pf, hb, hf = perfil_bolinha(p)
    rmax = float(pf[:, 0].max())
    mg, t, aba, folga = 15.0, 3.0, 8.0, 0.25
    esp_base, plug = 2.5, 3.0
    M = math.ceil(rmax + mg)
    v0, v1 = -mg, hf
    sol = Manifold.revolve(CrossSection([pf]), 128).rotate((-90, 0, 0))    # eixo -> v (y)
    meio = sol.trim_by_plane((0, 0, 1), -0.3).trim_by_plane((0, -1, 0), -(v1 - folga))
    chaves = [(s * (M - mg / 2), v) for s in (-1, 1) for v in (v0 + 6, (v1 + v0) / 2 + 4)]

    def bandeja(lado: str) -> Manifold:
        abax = CrossSection.square((2 * (M + t + 3), v1 - v0 + 2 * (t + 3))).translate((-(M + t + 3), v0 - t - 3))
        plg = CrossSection.square((2 * (M - folga), v1 - v0 - 2 * folga)).translate((-(M - folga), v0 + folga))
        b = (abax.extrude(esp_base).translate((0, 0, -plug - esp_base))
             + plg.extrude(plug + 0.01).translate((0, 0, -plug)) + meio)
        for u, v in chaves:
            esf = Manifold.sphere(3.0 if lado == "A" else 2.6, 48).translate((u, v, 0))
            b = b + esf.trim_by_plane((0, 0, 1), 0) if lado == "A" else b - esf
        return b

    H = plug + rmax + mg
    vm = (v0 + v1) / 2
    ext = CrossSection.square((2 * (M + t), v1 - v0 + 2 * t)).translate((-(M + t), v0 - t))
    inte = CrossSection.square((2 * M, v1 - v0)).translate((-M, v0))
    corte = CrossSection.square((2 * (M + t) + 2, v1 - vm + t + 1)).translate((-(M + t) - 1, vm))
    u = (ext - inte) ^ corte
    for s in (-1, 1):
        u = u + CrossSection.square((t + aba, t)).translate((M if s > 0 else -(M + t + aba), vm))
    moldura = u.extrude(H).translate((0, -vm, 0))
    peca = Manifold.revolve(CrossSection([perfil_bolinha(p, funil=False)[0]]), 96)
    return {"bolinha_bandeja_A": bandeja("A"), "bolinha_bandeja_B": bandeja("B"),
            "bolinha_moldura_U": moldura,
            "bolinha_presilha": presilha(ParamsPrato(parede=t, aba_presilha=aba)),
            "_bolinha_peca": peca, "_dims": (2 * M, v1 - v0, rmax + mg)}


# --------------------------------------------------------------------------
def main() -> None:
    p = ParamsMant()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for f in fields(p):
        v = getattr(p, f.name)
        opt = "--" + f.name.replace("_", "-")
        if isinstance(v, bool):
            ap.add_argument(opt, type=lambda s: s.lower() in ("1", "sim", "true", "s"), default=v)
        else:
            ap.add_argument(opt, type=type(v), default=v)
    raiz = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--saida", default=os.path.join(raiz, "stl", "mantegueira"))
    ap.add_argument("--peca", action="store_true", help="exporta também as peças, para conferir")
    a = ap.parse_args()
    p = ParamsMant(**{f.name: getattr(a, f.name) for f in fields(p)})
    os.makedirs(a.saida, exist_ok=True)

    ct, cb = camadas_tampa(p), camadas_base(p)
    bt = None
    cb = boca_embaixo(cb)
    mt, topo_t, peg_t = matriz(p, ct)
    mt = mt - marca(p).translate((0, 0, topo_t))       # a marca da tampa vem da matriz
    mb, topo_b, peg_b = matriz(p, cb)
    alt_t, alt_b = topo_t + p.margem_gesso, topo_b + p.margem_gesso
    mol = moldura(p, [peg_t, peg_b], [alt_t, alt_b])
    if p.logo:
        print(f"  logo: {mol['origem']}")
    pecas = {"matriz_tampa": mt, "matriz_base": mb, "pino_tampa": pino(p, topo_t), "pino_base": pino(p, topo_b),
             "parede_longa": mol["longa"], "parede_longa_logo": mol["longa_logo"], "parede_curta": mol["curta"]}
    bm = bolinha_moldes(p)
    dims_b = bm.pop("_dims")
    bol_peca = bm.pop("_bolinha_peca")
    pecas.update(bm)
    if a.peca:
        pecas["peca_bolinha_conferencia"] = bol_peca
        pecas["peca_tampa_conferencia"] = peca_tampa(p)
        pecas["peca_base_conferencia"] = peca_base(p)
    print("[mantegueira]")
    for nome, m in pecas.items():
        tm = para_trimesh(m)
        assert tm.is_watertight, f"{nome} não está fechado"
        tm.export(os.path.join(a.saida, f"{nome}.stl"))
        dx, dy, dz = tm.extents
        print(f"  {nome:24s} {dx:6.1f} x {dy:6.1f} x {dz:5.1f} mm")
    c = k(p)
    t, b = tampa_dims(p), base_dims(p)
    print(f"  Tampa pronta: {t['L']:.0f} x {t['W']:.0f} x {t['H']:.0f} mm + bolinha Ø {p.bolinha:g} "
          f"(altura total {t['H'] + p.bolinha + p.pescoco_altura:.0f} mm)")
    print(f"  Base pronta:  {b['L']:.0f} x {b['W']:.0f} x {b['H']:.0f} mm")
    print(f"  Moldura: interno {mol['Li']} x {mol['Wi']} mm, altura {mol['Hf']} mm")
    vb = dims_b[0] * dims_b[1] * dims_b[2] / 1000 * 0.9
    gb, wb = receita(vb)
    print(f"  Molde da bolinha: bloco {dims_b[0]:.0f} x {dims_b[1]:.0f} x {2*dims_b[2]:.0f} mm · por metade ~{gb:.0f} g de gesso + {wb:.0f} ml de água")
    for nome, mm, alt in (("tampa", mt, alt_t), ("base", mb, alt_b)):
        cx = Manifold.cube((mol["Li"], mol["Wi"], alt)).translate((-mol["Li"] / 2, -mol["Wi"] / 2, 0))
        v = (cx - matriz_cheia(p, ct if nome == "tampa" else cb, None)).volume() / 1000
        g, w = receita(v)
        print(f"  Molde da {nome}: encher até {alt:.0f} mm · ~{g/1000:.2f} kg de gesso + {w/1000:.2f} L de água")


def matriz_cheia(p: ParamsMant, cam, bt):
    S = p.altura_reservatorio
    H = cam[-1][0]
    boca = cam[0][1]
    res = [(0.0, boca.buffer(p.degrau_corte + S * math.tan(math.radians(p.saida_reservatorio)), join_style=1)),
           (S, boca.buffer(p.degrau_corte, join_style=1))]
    m = solido(res) + solido(cam, z0=S)
    if bt is not None:
        m = m + bt.translate((0, 0, S + H))
    return m


if __name__ == "__main__":
    main()
