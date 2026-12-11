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


def bloque(filas: list[tuple[str, int, str]], dias: int, hoy: dt.date) -> str:
    if not filas:
        return f"_Sin commits en los últimos {dias} días. Actualizado {hoy.isoformat()}._"
    total = sum(n for _, n, _ in filas)
    lineas = [
        f"**{total} commits en {len(filas)} proyectos** en los últimos {dias} días.",
        "",
        "| Proyecto | Commits | Último |",
        "|---|---:|---|",
    ]
    for nombre, n, fecha in filas:
        barra = "▰" * min(10, max(1, round(10 * n / filas[0][1])))
        lineas.append(f"| {nombre} | {barra} {n} | {fecha[:10]} |")
    lineas += ["", f"<sub>Actualizado solo el {hoy.isoformat()}. Incluye repos privados: se ve cuánto, no qué.</sub>"]
    return "\n".join(lineas)


def reescribir(readme: str, contenido: str) -> str:
    patron = re.compile(re.escape(INICIO) + r".*?" + re.escape(FIN), re.S)
    if not patron.search(readme):
        raise SystemExit("No encuentro los marcadores ACTIVIDAD en el README")
    return patron.sub(lambda _: f"{INICIO}\n{contenido}\n{FIN}", readme)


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
    readme = RAIZ / "README.md"
    readme.write_text(reescribir(readme.read_text(encoding="utf-8"), bloque(filas, cfg["dias"], ahora.date())), encoding="utf-8")
    print(f"{len(filas)} proyectos con actividad")
    return 0


if __name__ == "__main__":
    sys.exit(main())
