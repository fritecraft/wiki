#!/usr/bin/env python3
"""Dessin du serveur pour la page « Les coulisses » : façade 2U type R730xd (12 baies 3,5") en pixel art,
puis dessus et flanc droit en relief. Écrit public/pages/coulisses/serveur.png (132 x 36 px, affiché x5 sur la page).
Usage : python3 generators/dessins/serveur.py
"""
from pathlib import Path
import random
from PIL import Image
random.seed(7)
W, H = 120, 30
im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
px = im.load()

def c(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5)) + (255,)
def bruit(col, a=7):
    d = random.randint(-a, a)
    return tuple(max(0, min(255, v + d)) for v in col[:3]) + (255,)
def rect(x0, y0, x1, y1, col, n=0):
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            px[x, y] = bruit(c(col), n) if n else c(col)

NOIR = '#0d0d10'
# châssis
rect(0, 0, W - 1, H - 1, NOIR)
rect(1, 1, W - 2, H - 2, '#2b2b31', 6)
rect(1, 1, W - 2, 1, '#55555e', 4)          # arête haute éclairée
rect(1, H - 2, W - 2, H - 2, '#17171b')     # ombre basse
# oreilles de baie
for x0 in (1, W - 13):
    rect(x0, 2, x0 + 11, H - 3, '#36363e', 6)
    rect(x0 + (11 if x0 == 1 else 0), 2, x0 + (11 if x0 == 1 else 0), H - 3, '#1c1c21')
# oreille gauche : bouton marche, écran, voyants
rect(4, 5, 8, 9, '#1a1a1e'); rect(5, 6, 7, 8, '#38d34f'); px[6, 7] = c('#b6ffbf')
rect(3, 13, 9, 16, '#0f2c44'); rect(4, 14, 8, 15, '#2f8fd6'); px[5, 14] = c('#9fd8ff'); px[7, 15] = c('#9fd8ff')
px[4, 20] = c('#3aa0ff'); px[6, 20] = c('#3cff5a'); px[8, 20] = c('#3cff5a')
rect(3, 23, 9, 25, '#26262c'); rect(4, 24, 8, 24, '#8a8a94')   # poignée
# oreille droite : grille d'aération, ports
for y in range(4, 18, 2):
    rect(W - 11, y, W - 4, y, '#141418')
rect(W - 10, 20, W - 7, 22, '#121215'); rect(W - 9, 21, W - 8, 21, '#3a5fa8')   # USB
rect(W - 10, 24, W - 5, 26, '#26262c'); rect(W - 9, 25, W - 6, 25, '#8a8a94')   # poignée
# 12 baies de disques 3,5" (4 colonnes x 3 rangées)
X0, Y0, BW, BH = 14, 3, 22, 8
for r in range(3):
    for k in range(4):
        x, y = X0 + k * (BW + 1), Y0 + r * (BH + 1)
        rect(x, y, x + BW - 1, y + BH - 1, '#101013')
        rect(x + 1, y + 1, x + BW - 2, y + BH - 2, '#3b3b43', 5)
        # façade alvéolée (trous d'aération)
        for xx in range(x + 2, x + BW - 6):
            for yy in range(y + 2, y + BH - 3):
                if (xx + yy) % 2 == 0:
                    px[xx, yy] = bruit(c('#22222a'), 3)
        # loquet argenté
        rect(x + 2, y + BH - 3, x + BW - 7, y + BH - 3, '#a9a9b3', 4)
        px[x + 2, y + BH - 3] = c('#d4d4dc')
        # voyants du disque
        px[x + BW - 4, y + 2] = c('#3cff5a')
        act = random.random()
        px[x + BW - 4, y + 4] = c('#ffb02e') if act < 0.25 else c('#3cff5a') if act < 0.7 else c('#1f5a2a')
        rect(x + BW - 3, y + 1, x + BW - 2, y + BH - 2, '#2e2e35')
face = im
random.seed(3)
W, H = face.size
D = 6                                   # profondeur visible du dessus
out = Image.new('RGBA', (W + D, H + D), (0, 0, 0, 0))
px = out.load()
def br(col, a):
    d = random.randint(-a, a); return tuple(max(0, min(255, v + d)) for v in col) + (255,)
# dessus : parallélogramme décalé vers la droite (vu légèrement d'en haut)
for y in range(D):
    x0 = D - y
    for x in range(x0, x0 + W):
        if y == 0 or x == x0 or x == x0 + W - 1:
            px[x, y] = (13, 13, 16, 255)
        else:
            px[x, y] = br((78, 78, 88), 6)
# flanc droit
for x in range(W, W + D):
    k = x - W
    for y in range(D - k, D - k + H):
        if y >= H + D: continue
        px[x, y] = (13, 13, 16, 255) if (x == W + D - 1 or y == D - k + H - 1) else br((30, 30, 35), 4)
out.paste(face, (0, D), face)
out.save(Path(__file__).resolve().parents[2] / 'public/pages/coulisses/serveur.png')
