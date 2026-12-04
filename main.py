#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI (make.fun).

Menulis satu cerita pendek Bahasa Indonesia ke
$MAKEFUN_OUTPUT_DIR/entry.txt, lalu memverifikasi baca-balik:
file harus teks UTF-8 sepanjang 1-1000 karakter (gate kit).
Hanya memakai pustaka standar Python.
"""

import os

STORY = (
    "Desa kami akan tenggelam bulan depan. Bendungan baru butuh air, "
    "dan air butuh rumah kami.\n"
    "\n"
    "Aku meminjam tape recorder Ayah dan merekam semuanya: ayam "
    "berkokok, lesung menumbuk cabai, Nenek menyanyi sambil menjemur "
    "kain, sungai yang memukul batu di belakang rumah. Setiap kaset "
    "kuberi label dengan spidol: Pagi, Pasar, Nenek.\n"
    "\n"
    "Malam terakhir, aku merekam Nenek bernyanyi di beranda. "
    "Tangannya yang keriput menepuk lututku mengikuti irama.\n"
    "\n"
    "Kini kami tinggal di rumah susun lantai tujuh. Setiap malam "
    "Nenek memutar kaset berlabel Nenek, matanya terpejam, dan desa "
    "kami hidup lagi di antara suara-suara itu.\n"
    "\n"
    "Kemarin, kasetnya habis. Nenek menekan tombol rekam, "
    "mendekatkan mulutnya ke mikrofon, lalu berkata, "
    "\u201cIni rumah kita. Jangan lupa.\u201d"
)

MAX_CHARS = 1000


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)

    # Verifikasi baca-balik: baca lagi dan periksa gate kit.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == STORY, "round-trip mismatch"
    assert 1 <= len(back) <= MAX_CHARS, (
        f"entry length {len(back)} outside 1..{MAX_CHARS}"
    )
    assert back.strip(), "entry is only whitespace"
    print(f"wrote {path}: {len(back)} characters, "
          f"{len(back.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
