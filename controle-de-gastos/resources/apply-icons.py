"""Troca os ícones padrão do projeto Android (gerado pelo Capacitor) pelo ícone do app."""
import os
from PIL import Image

RES = "android/app/src/main/res"
legacy = Image.open("resources/legacy.png").convert("RGBA")
fg = Image.open("resources/ic_launcher_foreground.png").convert("RGBA")

# tamanhos do ícone legado e do primeiro plano adaptativo (108dp) por densidade
dens = {"mdpi": (48, 108), "hdpi": (72, 162), "xhdpi": (96, 216), "xxhdpi": (144, 324), "xxxhdpi": (192, 432)}
for d, (leg, fgs) in dens.items():
    folder = os.path.join(RES, "mipmap-" + d)
    if not os.path.isdir(folder):
        continue
    legacy.resize((leg, leg), Image.LANCZOS).save(os.path.join(folder, "ic_launcher.png"))
    legacy.resize((leg, leg), Image.LANCZOS).save(os.path.join(folder, "ic_launcher_round.png"))
    fg.resize((fgs, fgs), Image.LANCZOS).save(os.path.join(folder, "ic_launcher_foreground.png"))

bg = os.path.join(RES, "values", "ic_launcher_background.xml")
with open(bg, "w", encoding="utf-8") as f:
    f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0A6C8C</color>\n</resources>\n')
print("icones aplicados")
