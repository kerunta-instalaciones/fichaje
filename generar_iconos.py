"""© 2026 Mario. Todos los derechos reservados.
Genera los iconos de la app (iniciales KI de KERUNTA INSTALACIONES). Uso: python3 generar_iconos.py"""
from PIL import Image, ImageDraw, ImageFont

FONDO, TEXTO, ACENTO = (22, 50, 79), (255, 255, 255), (46, 168, 102)
FUENTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def icono(lado, redondo=False):
    esc = 4  # se dibuja grande y se reduce: bordes suaves
    L = lado * esc
    img = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if redondo:
        d.rounded_rectangle([0, 0, L - 1, L - 1], radius=int(L * 0.22), fill=FONDO)
    else:  # «maskable»: lleno hasta el borde; el móvil lo recorta a su forma
        d.rectangle([0, 0, L, L], fill=FONDO)
    f = ImageFont.truetype(FUENTE, int(L * 0.36))
    caja = d.textbbox((0, 0), 'KI', font=f)
    w, h = caja[2] - caja[0], caja[3] - caja[1]
    x, y = (L - w) / 2 - caja[0], (L - h) / 2 - caja[1] - L * 0.04
    d.text((x, y), 'KI', font=f, fill=TEXTO)
    # raya verde bajo las letras (el verde del botón «Entrada»)
    ancho, alto = w * 0.9, L * 0.035
    y0 = y + caja[3] + L * 0.06
    d.rounded_rectangle([(L - ancho) / 2, y0, (L + ancho) / 2, y0 + alto], radius=alto / 2, fill=ACENTO)
    return img.resize((lado, lado), Image.LANCZOS)


for lado in (192, 512):
    icono(lado).save(f'icono-{lado}.png')
icono(180).convert('RGB').save('apple-touch-icon.png')  # iPhone: sin transparencia, él redondea
icono(64, redondo=True).save('favicon.png')
