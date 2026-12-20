#!/usr/bin/env python3
"""Rychlý test: vyfotí snímek kamerou a zobrazí ho na e-ink displeji.
Ovladač: Waveshare epd4in0e (E-paper_Separate_Program/4inch_e-Paper_E), zdroj github.com/waveshareteam/e-Paper
Použití:  python3 foto_na_displej.py            (vyfotí nový snímek)
          python3 foto_na_displej.py fotka.jpg  (zobrazí existující soubor)
"""
import os, sys, subprocess
from PIL import Image, ImageOps, ImageEnhance

LIB = os.path.expanduser('~/e-Paper/E-paper_Separate_Program/4inch_e-Paper_E/RaspberryPi_JetsonNano/python/lib')
sys.path.append(LIB)
from waveshare_epd import epd4in0e

src = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/snimek.jpg')
if len(sys.argv) == 1:
    print('Fotím…')
    subprocess.run(['rpicam-still', '-n', '-t', '2000', '--width', '2304', '--height', '1296', '-o', src], check=True)

img = Image.open(src).convert('RGB')
img = ImageOps.fit(img, (600, 400), Image.LANCZOS)        # ořez na 600x400 (na šířku)
img = ImageEnhance.Color(img).enhance(1.6)                # e-ink má bledé barvy → víc sytosti
img = ImageEnhance.Contrast(img).enhance(1.2)

print('Kreslím na displej (cca 20–30 s)…')
epd = epd4in0e.EPD()
epd.init()
epd.display(epd.getbuffer(img))   # getbuffer otočí obraz a převede na 6 barev (Floyd–Steinberg)
epd.sleep()
print('Hotovo.')
