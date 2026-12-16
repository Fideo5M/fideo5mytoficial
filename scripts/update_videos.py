#!/usr/bin/env python3
"""Actualiza la sección de vídeos de la web de Fideo5M con lo último de YouTube.

Lee los últimos vídeos del canal con yt-dlp (sin clave de API):
- Último vídeo largo: https://www.youtube.com/@Fideo5M/videos
- Últimos 3 Shorts:   https://www.youtube.com/@Fideo5M/shorts

Y sustituye el contenido entre los marcadores de index.html:
  <!-- AUTO:VIDEO:START --> ... <!-- AUTO:VIDEO:END -->
  <!-- AUTO:SHORTS:START --> ... <!-- AUTO:SHORTS:END -->

Uso: python3 scripts/update_videos.py [ruta/a/index.html]
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

CHANNEL = "@Fideo5M"
INDEX = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("index.html")


def fetch(url: str, limit: int):
    """Devuelve [(video_id, título)] de una pestaña del canal."""
    out = subprocess.run(
        ["yt-dlp", "--no-warnings", "--flat-playlist",
         "--playlist-end", str(limit),
         "--print", "%(id)s|%(title)s", url],
        capture_output=True, text=True, check=True, timeout=120,
    ).stdout
    videos = []
    for line in out.splitlines():
        if "|" not in line:
            continue
        vid, title = line.split("|", 1)
        videos.append((vid.strip(), title.strip()))
    return videos


def video_card(vid: str, title: str) -> str:
    t = html.escape(title)
    return f'''<a href="https://youtu.be/{vid}" target="_blank" class="group block relative rounded-3xl overflow-hidden bg-cardBg border border-[#ff6b00]/30 glow-orange hover:border-[#ff6b00] transition-all">
                    <div class="relative w-full aspect-video bg-cover bg-center" style="background-image: url('https://img.youtube.com/vi/{vid}/maxresdefault.jpg');">
                        <div class="absolute inset-0 bg-black/30 group-hover:bg-black/10 transition-colors"></div>
                        <div class="absolute inset-0 flex items-center justify-center">
                            <div class="w-20 h-20 rounded-full bg-[#FF0000] text-white flex items-center justify-center text-3xl shadow-2xl group-hover:scale-110 transition-transform">
                                <i class="fa-solid fa-play ml-1"></i>
                            </div>
                        </div>
                    </div>
                    <div class="p-6 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
                        <div>
                            <h4 class="text-xl font-extrabold text-white group-hover:text-[#ffa800] transition-colors">{t}</h4>
                            <p class="text-xs text-gray-400 mt-1">Fideo5M</p>
                        </div>
                        <span class="px-5 py-2.5 rounded-xl bg-[#FF0000] text-white font-bold text-xs flex items-center space-x-2 shrink-0">
                            <i class="fa-brands fa-youtube"></i>
                            <span>Ver en YouTube</span>
                        </span>
                    </div>
                </a>'''


def short_card(vid: str, title: str) -> str:
    t = html.escape(title)
    return f'''<a href="https://www.youtube.com/watch?v={vid}" target="_blank" class="group block rounded-2xl overflow-hidden bg-cardBg border border-white/10 hover:border-[#ff6b00]/60 transition-all hover:-translate-y-1 shadow-xl">
                        <div class="relative w-full aspect-[9/16] bg-cover bg-center" style="background-image: url('https://img.youtube.com/vi/{vid}/hqdefault.jpg');">
                            <div class="absolute inset-0 bg-black/20 group-hover:bg-black/0 transition-colors"></div>
                            <div class="absolute inset-0 flex items-center justify-center">
                                <div class="w-14 h-14 rounded-full bg-[#FF0000] text-white flex items-center justify-center text-xl shadow-lg group-hover:scale-110 transition-transform">
                                    <i class="fa-solid fa-play ml-1"></i>
                                </div>
                            </div>
                        </div>
                        <div class="p-4">
                            <h4 class="font-bold text-white text-sm group-hover:text-[#ffa800] transition-colors">{t}</h4>
                            <span class="text-xs text-[#00e5b7] font-semibold mt-1 block">#Shorts</span>
                        </div>
                    </a>'''


def replace_block(text: str, start: str, end: str, new_inner: str) -> str:
    pat = re.compile(
        re.escape(start) + r".*?" + re.escape(end), re.S)
    new, n = pat.subn(f"{start}\n{new_inner}\n                {end}", text, count=1)
    if n != 1:
        raise SystemExit(f"No se encontró el bloque {start} ... {end} en {INDEX}")
    return new


def main() -> None:
    longs = fetch(f"https://www.youtube.com/{CHANNEL}/videos", 1)
    shorts = fetch(f"https://www.youtube.com/{CHANNEL}/shorts", 3)
    if not longs or not shorts:
        raise SystemExit("yt-dlp no devolvió vídeos; no se toca index.html")

    text = INDEX.read_text(encoding="utf-8")
    text = replace_block(
        text, "<!-- AUTO:VIDEO:START -->", "<!-- AUTO:VIDEO:END -->",
        video_card(*longs[0]))
    text = replace_block(
        text, "<!-- AUTO:SHORTS:START -->", "<!-- AUTO:SHORTS:END -->",
        "\n\n                    ".join(short_card(v, t) for v, t in shorts))
    INDEX.write_text(text, encoding="utf-8")
    print(f"Vídeo: {longs[0][1]}")
    print(f"Shorts: {', '.join(t for _, t in shorts)}")


if __name__ == "__main__":
    main()
