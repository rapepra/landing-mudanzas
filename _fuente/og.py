"""Genera og-image.png (1200×630) para redes y buscadores:  python3 _fuente/og.py"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
F = "/System/Library/Fonts/Supplemental/"
negrita, normal = ImageFont.truetype(F + "Arial Bold.ttf", 74), ImageFont.truetype(F + "Arial.ttf", 34)
pequena, oferta = ImageFont.truetype(F + "Arial Bold.ttf", 30), ImageFont.truetype(F + "Arial Bold.ttf", 40)
im = Image.new("RGB", (1200, 630), "#F6F3EE")
d = ImageDraw.Draw(im)
logo = Image.open(RAIZ / "logo.png").convert("RGBA").resize((92, 92))
im.paste(logo, (80, 70), logo)
d.text((192, 92), "Presupuesta", font=pequena, fill="#1F1D1A")
d.text((192, 128), "Mudanzas", font=pequena, fill="#C2410C")
d.text((80, 228), "Presupuestos de mudanzas", font=negrita, fill="#1F1D1A")
d.text((80, 312), "con IA, desde el móvil.", font=negrita, fill="#C2410C")
d.text((80, 418), "Dicta el servicio · Repasa las partidas · Envía el PDF en el idioma del cliente", font=normal, fill="#6B655D")
d.rounded_rectangle((80, 488, 640, 566), radius=39, fill="#1F1D1A")
d.text((112, 506), "1 € + IVA/mes durante 6 meses", font=oferta, fill="#FFFFFF")
im.save(RAIZ / "og-image.png", optimize=True)
print("og-image.png listo")
