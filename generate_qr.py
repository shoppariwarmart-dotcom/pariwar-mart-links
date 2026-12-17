#!/usr/bin/env python3
import sys
from pathlib import Path
import qrcode
import qrcode.image.svg

if len(sys.argv) != 2:
    raise SystemExit(
        'Usage: python generate_qr.py "https://YOUR-USERNAME.github.io/pariwar-mart-links/"'
    )

url = sys.argv[1].strip()
if not (url.startswith("https://") or url.startswith("http://")):
    raise SystemExit("Please provide a complete URL beginning with https://")

# High error correction, generous quiet zone, and print-friendly output.
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=12,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

png_path = Path("pariwar-mart-qr.png")
qr.make_image(fill_color="black", back_color="white").save(png_path)

svg_factory = qrcode.image.svg.SvgPathImage
svg_img = qrcode.make(
    url,
    image_factory=svg_factory,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    border=4,
)
svg_path = Path("pariwar-mart-qr.svg")
svg_img.save(str(svg_path))

print(f"Created {png_path.resolve()}")
print(f"Created {svg_path.resolve()}")
print("The QR code is static and encodes the supplied landing-page URL.")
