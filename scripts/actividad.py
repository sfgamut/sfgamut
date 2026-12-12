"""Reescribe la sección "Ahora mismo" del README con la actividad reciente.

Lee los commits de los últimos N días en los repos de actividad.json usando la API de
GitHub. Con PROFILE_TOKEN (token de solo lectura) también cuenta repos privados; solo
publica el nombre visible y el número de commits, nunca mensajes ni código.
Sin token, cuenta solo los repos públicos.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
from html import escape
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
INICIO, FIN = "<!-- ACTIVIDAD:INICIO -->", "<!-- ACTIVIDAD:FIN -->"


def pedir(url: str, token: str | None) -> list[dict]:
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code in (403, 404, 409):  # sin acceso, límite o repo vacío
            print(f"aviso: {e.code} en {url.split('?')[0]}", file=sys.stderr)
            return []
        raise


def contar(repo: str, autor: str, desde: dt.datetime, token: str | None) -> tuple[int, str | None]:
    total, ultimo, pagina = 0, None, 1
    while True:
        url = (
            f"https://api.github.com/repos/{repo}/commits?author={autor}"
            f"&since={desde.strftime('%Y-%m-%dT%H:%M:%SZ')}&per_page=100&page={pagina}"
        )
        datos = pedir(url, token)
        if not datos:
            return total, ultimo
        if ultimo is None:
            ultimo = datos[0]["commit"]["committer"]["date"]
        total += len(datos)
        if len(datos) < 100:
            return total, ultimo
        pagina += 1


TEXTOS = {
    "es": ("commits en {p} proyectos en los últimos {d} días",
           "Se actualiza solo cada mañana e incluye repos privados: se ve cuánto, no qué."),
    "en": ("commits across {p} projects in the last {d} days",
           "Updated every morning, private repos included: it shows how much, not what."),
}


def bloque(filas: list[tuple[str, int, str]], dias: int, hoy: dt.date, lang: str = "es") -> str:
    alt, nota = TEXTOS[lang]
    total = sum(n for _, n, _ in filas)
    return (
        f'<img src="assets/actividad.svg" width="100%" alt="{total} {alt.format(p=len(filas), d=dias)}">\n\n'
        f"<sub>{nota}</sub>"
    )


def svg(filas: list[tuple[str, int, str]], dias: int, hoy: dt.date) -> str:
    """Tarjeta oscura con una barra por proyecto."""
    alto = 90 + 44 * max(1, len(filas))
    total = sum(n for _, n, _ in filas)
    tope = max((n for _, n, _ in filas), default=1)
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{alto}" viewBox="0 0 800 {alto}">',
        '<style>text{font-family:-apple-system,Segoe UI,Inter,sans-serif}.m{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}</style>',
        f'<rect width="800" height="{alto}" rx="14" fill="#161b22" stroke="#30363d"/>',
        f'<text x="28" y="44" fill="#f0f6fc" font-size="22" font-weight="700">{total} commits · {len(filas)} projects</text>',
        f'<text x="772" y="44" fill="#8b949e" font-size="14" text-anchor="end" class="m">last {dias} days · {hoy.isoformat()}</text>',
    ]
    colores = ["#58a6ff", "#ffb040", "#f05a82", "#7ed660", "#be8cff", "#5ad2be"]
    for i, (nombre, n, fecha) in enumerate(filas):
        y = 80 + 44 * i
        ancho = max(6, int(400 * n / tope))
        c = colores[i % len(colores)]
        p += [
            f'<text x="28" y="{y + 20}" fill="#c9d1d9" font-size="16">{escape(nombre)}</text>',
            f'<rect x="320" y="{y + 6}" width="{ancho}" height="18" rx="9" fill="{c}"/>',
            f'<text x="{320 + ancho + 10}" y="{y + 20}" fill="{c}" font-size="15" class="m">{n}</text>',
        ]
    if not filas:
        p.append('<text x="28" y="104" fill="#8b949e" font-size="16">No commits in this period.</text>')
    p.append("</svg>")
    return "\n".join(p)


def reescribir(readme: str, contenido: str) -> str:
    patron = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIN), re.S)
    if not patron.search(readme):
        raise SystemExit("No encuentro los marcadores ACTIVIDAD en el README")
    return patron.sub(lambda _: f"{INICIO}\n{contenido}\n{FIN}", readme)


BANNERS = ["ojo", "choque", "impacto"]


def rotar_banner(readme: str, hoy: dt.date) -> str:
    """Cada día una escena distinta de SATOR en el banner."""
    v = BANNERS[hoy.toordinal() % len(BANNERS)]
    return re.sub(r"assets/banner-[a-z]+\.gif", f"assets/banner-{v}.gif", readme)


def main() -> int:
    cfg = json.loads((RAIZ / "scripts" / "actividad.json").read_text(encoding="utf-8"))
    token = os.environ.get("PROFILE_TOKEN") or os.environ.get("GITHUB_TOKEN")
    ahora = dt.datetime.now(dt.timezone.utc)
    desde = ahora - dt.timedelta(days=cfg["dias"])
    filas = []
    for repo, nombre in cfg["repos"].items():
        n, ultimo = contar(repo, cfg["usuario"], desde, token)
        if n:
            filas.append((nombre, n, ultimo or ""))
    filas.sort(key=lambda f: f[1], reverse=True)
    (RAIZ / "assets").mkdir(exist_ok=True)
    (RAIZ / "assets" / "actividad.svg").write_text(svg(filas, cfg["dias"], ahora.date()), encoding="utf-8")
    for nombre, lang in (("README.md", "en"), ("README.es.md", "es")):
        readme = RAIZ / nombre
        texto = reescribir(readme.read_text(encoding="utf-8"), bloque(filas, cfg["dias"], ahora.date(), lang))
        readme.write_text(rotar_banner(texto, ahora.date()), encoding="utf-8")
    print(f"{len(filas)} proyectos con actividad")
    return 0


if __name__ == "__main__":
    sys.exit(main())
