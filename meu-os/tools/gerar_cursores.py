#!/usr/bin/env python3
"""Desenha o tema de cursor do LunoOS e grava no formato Xcursor.
Uso: gerar_cursores.py /caminho/usr/share/icons/meu-os-cursor"""
import math
import os
import struct
import sys

import cairo

TAMANHOS = (24, 32, 48)
CORPO = (0.106, 0.090, 0.188)   # #1b1730
BORDA = (0.929, 0.918, 0.965)   # #edeaf6
DESTAQUE = (0.949, 0.694, 0.204)  # #f2b134


def poligono(c, pontos):
    c.move_to(*pontos[0])
    for p in pontos[1:]:
        c.line_to(*p)
    c.close_path()


def capsula(c, x, y, l, a):
    r = min(l, a) / 2
    c.new_sub_path()
    c.arc(x + l - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + l - r, y + a - r, r, 0, math.pi / 2)
    c.arc(x + r, y + a - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def pintar(c, forma, borda=2.6):
    """Sombra suave, contorno claro e miolo escuro. A união das partes da forma
    fica com um contorno único."""
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for dy, extra, alfa in ((1.6, 2.0, 0.10), (1.0, 0.8, 0.18)):
        c.save()
        c.translate(0, dy)
        forma(c)
        c.set_source_rgba(0, 0, 0, alfa)
        c.set_line_width(borda + extra)
        c.stroke_preserve()
        c.fill()
        c.restore()
    forma(c)
    c.set_source_rgb(*BORDA)
    c.set_line_width(borda)
    c.stroke()
    forma(c)
    c.set_source_rgb(*CORPO)
    c.fill()


def seta(c):
    poligono(c, [(4, 3), (4, 23), (9.5, 18), (13, 26), (17, 24.3),
                 (13.5, 16.5), (21, 16)])


def mao(c):
    capsula(c, 10, 3, 4.5, 17)     # indicador
    capsula(c, 14.5, 11, 4, 10)
    capsula(c, 18.5, 12, 4, 10)
    capsula(c, 22.5, 13.5, 3.5, 9)
    capsula(c, 10, 15, 16, 13)     # palma
    poligono(c, [(5, 17), (8, 15.5), (13, 20), (13, 26)])  # polegar


def mao_aberta(c):
    for x, y in ((8, 7), (12.5, 4), (17, 5), (21.5, 8)):
        capsula(c, x, y, 4, 16)
    capsula(c, 8, 14, 17.5, 14)
    poligono(c, [(3, 15), (6, 13.5), (11, 19), (11, 25)])


def mao_fechada(c):
    for x, y in ((8, 11), (12.5, 9.5), (17, 10), (21.5, 11.5)):
        capsula(c, x, y, 4, 9)
    capsula(c, 8, 14, 17.5, 13)
    capsula(c, 5, 15, 6, 8)


def texto(c):
    poligono(c, [(11, 5), (21, 5), (21, 7.4), (17.2, 7.4), (17.2, 24.6),
                 (21, 24.6), (21, 27), (11, 27), (11, 24.6), (14.8, 24.6),
                 (14.8, 7.4), (11, 7.4)])


def seta_dupla(angulo):
    def forma(c):
        c.save()
        c.translate(16, 16)
        c.rotate(math.radians(angulo))
        poligono(c, [(-13, 0), (-6, -6), (-6, -2), (6, -2), (6, -6), (13, 0),
                     (6, 6), (6, 2), (-6, 2), (-6, 6)])
        c.restore()
    return forma


def mover(c):
    braco = [(1.5, -1.5), (1.5, -8), (4.5, -8), (0, -13), (-4.5, -8),
             (-1.5, -8), (-1.5, -1.5)]
    pontos = []
    for giros in range(4):
        for x, y in braco:
            for _ in range(giros):
                x, y = y, -x
            pontos.append((16 + x, 16 + y))
    poligono(c, pontos)


def mira(c):
    c.rectangle(15, 4, 2, 24)
    c.rectangle(4, 15, 24, 2)


def giro(c, cx, cy, raio, quadro, total):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for cor, largura, abertura in ((BORDA, raio * 0.65, 2 * math.pi),
                                   (CORPO, raio * 0.40, 2 * math.pi),
                                   (DESTAQUE, raio * 0.40, 1.9)):
        inicio = 2 * math.pi * quadro / total
        c.new_sub_path()
        c.arc(cx, cy, raio, inicio, inicio + abertura)
        c.set_source_rgb(*cor)
        c.set_line_width(largura)
        c.stroke()


def proibido(c):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for cor, largura in ((BORDA, 6.5), (CORPO, 3.5)):
        c.new_sub_path()
        c.arc(16, 16, 10, 0, 2 * math.pi)
        c.move_to(9, 9)
        c.line_to(23, 23)
        c.set_source_rgb(*cor)
        c.set_line_width(largura)
        c.stroke()


def renderizar(tamanho, desenho, quadro, total):
    escala = tamanho / 24
    lado = round(32 * escala)
    sup = cairo.ImageSurface(cairo.FORMAT_ARGB32, lado, lado)
    c = cairo.Context(sup)
    c.scale(escala, escala)
    desenho(c, quadro, total)
    sup.flush()
    return lado, bytes(sup.get_data())


def salvar(caminho, desenho, ponto, quadros=1, atraso=0):
    imagens = []
    for tamanho in TAMANHOS:
        for q in range(quadros):
            lado, pixels = renderizar(tamanho, desenho, q, quadros)
            xh, yh = (round(v * tamanho / 24) for v in ponto)
            bloco = struct.pack("<9I", 36, 0xfffd0002, tamanho, 1,
                                lado, lado, xh, yh, atraso) + pixels
            imagens.append((tamanho, bloco))
    posicao = 16 + 12 * len(imagens)
    indice = b""
    for tamanho, bloco in imagens:
        indice += struct.pack("<3I", 0xfffd0002, tamanho, posicao)
        posicao += len(bloco)
    with open(caminho, "wb") as arq:
        arq.write(struct.pack("<4s3I", b"Xcur", 16, 0x10000, len(imagens)))
        arq.write(indice + b"".join(b for _, b in imagens))


def simples(forma):
    return lambda c, q, t: pintar(c, forma)


def carregando(c, q, t):
    giro(c, 16, 16, 9, q, t)


def progresso(c, q, t):
    pintar(c, seta)
    giro(c, 23, 24, 5, q, t)


# nome: (desenho, ponto ativo, quadros, atraso em ms, apelidos)
CURSORES = {
    "default": (simples(seta), (4, 3), 1, 0,
                "left_ptr arrow top_left_arrow"),
    "pointer": (simples(mao), (12, 3), 1, 0,
                "hand1 hand2 pointing_hand e29285e634086352946a0e7090d73106"),
    "text": (simples(texto), (16, 16), 1, 0, "xterm ibeam"),
    "wait": (carregando, (16, 16), 12, 70, "watch"),
    "progress": (progresso, (4, 3), 12, 70,
                 "left_ptr_watch half-busy 3ecb610c1bf2410f44200f48c40d3599"),
    "grab": (simples(mao_aberta), (16, 14), 1, 0, "openhand"),
    "grabbing": (simples(mao_fechada), (16, 16), 1, 0,
                 "closedhand fleur_grabbing dnd-none"),
    "move": (simples(mover), (16, 16), 1, 0, "fleur all-scroll size_all"),
    "ew-resize": (simples(seta_dupla(0)), (16, 16), 1, 0,
                  "sb_h_double_arrow h_double_arrow left_side right_side "
                  "col-resize e-resize w-resize size_hor"),
    "ns-resize": (simples(seta_dupla(90)), (16, 16), 1, 0,
                  "sb_v_double_arrow v_double_arrow top_side bottom_side "
                  "row-resize n-resize s-resize size_ver"),
    "nwse-resize": (simples(seta_dupla(45)), (16, 16), 1, 0,
                    "top_left_corner bottom_right_corner nw-resize se-resize "
                    "size_fdiag"),
    "nesw-resize": (simples(seta_dupla(135)), (16, 16), 1, 0,
                    "top_right_corner bottom_left_corner ne-resize sw-resize "
                    "size_bdiag"),
    "crosshair": (simples(mira), (16, 16), 1, 0, "cross tcross"),
    "not-allowed": (lambda c, q, t: proibido(c), (16, 16), 1, 0,
                    "crossed_circle forbidden circle"),
}


def main(destino):
    pasta = os.path.join(destino, "cursors")
    os.makedirs(pasta, exist_ok=True)
    for nome, (desenho, ponto, quadros, atraso, apelidos) in CURSORES.items():
        salvar(os.path.join(pasta, nome), desenho, ponto, quadros, atraso)
        for apelido in apelidos.split():
            link = os.path.join(pasta, apelido)
            if os.path.lexists(link):
                os.remove(link)
            os.symlink(nome, link)
    with open(os.path.join(destino, "index.theme"), "w") as arq:
        arq.write("[Icon Theme]\nName=meu-os-cursor\n"
                  "Comment=Cursor do LunoOS\n")


if __name__ == "__main__":
    main(sys.argv[1])
