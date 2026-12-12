"""Guarda una fila diaria con las métricas del plan en metrics/history.csv.

Solo cifras públicas: contribuciones del último año (gráfica pública), estrellas,
seguidores, repos públicos y PRs aceptados en repos de otros.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

USUARIO = "sfgamut"
RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO = RAIZ / "metrics" / "history.csv"
CAMPOS = ["fecha", "contribuciones_ano", "prs_externos_aceptados", "repos_publicos",
          "estrellas_max", "estrellas_total", "seguidores"]


def api(url: str, token: str | None, cuerpo: dict | None = None) -> dict | list:
    datos = json.dumps(cuerpo).encode() if cuerpo else None
    req = urllib.request.Request(url, data=datos, headers={"Accept": "application/vnd.github+json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def medir(token: str | None) -> dict:
    q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions}}}}"
    g = api("https://api.github.com/graphql", token, {"query": q, "variables": {"u": USUARIO}})
    contrib = g["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    repos = api(f"https://api.github.com/users/{USUARIO}/repos?type=owner&per_page=100", token)
    estrellas = [r["stargazers_count"] for r in repos if not r.get("fork")]
    user = api(f"https://api.github.com/users/{USUARIO}", token)
    prs = api("https://api.github.com/search/issues?q="
              + urllib.request.quote(f"author:{USUARIO} is:pr is:merged -user:{USUARIO}"), token)
    return {
        "fecha": dt.date.today().isoformat(),
        "contribuciones_ano": contrib,
        "prs_externos_aceptados": prs["total_count"],
        "repos_publicos": len(estrellas),
        "estrellas_max": max(estrellas, default=0),
        "estrellas_total": sum(estrellas),
        "seguidores": user["followers"],
    }


def guardar(fila: dict, archivo: Path = ARCHIVO) -> None:
    archivo.parent.mkdir(exist_ok=True)
    filas = []
    if archivo.exists():
        with archivo.open(encoding="utf-8") as f:
            filas = [r for r in csv.DictReader(f) if r["fecha"] != fila["fecha"]]
    filas.append({k: str(v) for k, v in fila.items()})
    with archivo.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(filas)


if __name__ == "__main__":
    fila = medir(os.environ.get("GITHUB_TOKEN"))
    guardar(fila)
    print(fila)
    sys.exit(0)
