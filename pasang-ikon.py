#!/usr/bin/env python3
"""Pasang ikon final Documora (D hijau) ke resource Android upstream.

Pemakaian: pasang-ikon.py <ikon.png.b64> <folder res Android>
Ikon master disimpan base64 teks di repo dapur (push konektor hanya UTF-8),
di-decode di sini lalu digenerate semua density: launcher + round,
shortcut kamera/OCR, splash, icon.png dalam aplikasi, dan monochrome
(ikon bertema) dari siluet bagian terang master. Vector bawaan upstream
yang namanya sama dihapus supaya PNG density yang dipakai.
"""
import base64
import io
import os
import sys

from PIL import Image

DENSITIES = {"ldpi": 0.75, "mdpi": 1.0, "hdpi": 1.5, "xhdpi": 2.0, "xxhdpi": 3.0, "xxxhdpi": 4.0}


def save(img, path, size):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.resize((size, size), Image.LANCZOS).save(path, "PNG")
    print("ikon:", path, size)


def main():
    b64_path, res = sys.argv[1], sys.argv[2]
    master = Image.open(io.BytesIO(base64.b64decode(open(b64_path).read()))).convert("RGBA")

    # monochrome: putih di bagian terang (dokumen + kurung sudut), transparan sisanya
    gray = master.convert("L")
    mono = Image.new("RGBA", master.size, (255, 255, 255, 0))
    mono.putalpha(gray.point(lambda v: 255 if v > 200 else 0))

    for density, scale in DENSITIES.items():
        launcher = round(48 * scale)
        if density != "ldpi":  # mipmap upstream mulai mdpi
            for name in ("ic_launcher.png", "ic_launcher_round.png", "shortcut_camera.png"):
                save(master, os.path.join(res, f"mipmap-{density}", name), launcher)
        save(master, os.path.join(res, f"drawable-{density}", "icon.png"), round(128 * scale))
        for name in ("ic_launcher_foreground.png", "shortcut_camera_foreground.png", "shortcut_ocr_foreground.png"):
            save(master, os.path.join(res, f"drawable-{density}", name), round(108 * scale))
        save(master, os.path.join(res, f"drawable-{density}", "splash_icon.png"), round(100 * scale))
        save(mono, os.path.join(res, f"drawable-{density}", "icon_monochrome.png"), round(108 * scale))

    # vector bawaan upstream dengan nama resource yang sama: hapus,
    # kalau tidak, drawable/ (tanpa density) menimpa PNG di sebagian perangkat
    for rel in (
        "drawable/ic_launcher_foreground.xml",
        "drawable-night/ic_launcher_foreground.xml",
        "drawable/shortcut_camera_foreground.xml",
        "drawable/shortcut_ocr_foreground.xml",
        "drawable/splash_icon.xml",
        "drawable/icon_monochrome.xml",
        "drawable-anydpi-v21/icon_monochrome.xml",
    ):
        path = os.path.join(res, rel)
        if os.path.exists(path):
            os.remove(path)
            print("hapus vector bawaan:", path)


if __name__ == "__main__":
    main()
