<img src="assets/hero.png" alt="SATOR, DEDALUS, HTER y allocation-frontier abiertos como ventanas">

# Te doy la bienvenida a mi laboratorio

Soy **Samuel Fonseca**, en Bogotá. Construyo sistemas donde la IA propone y algo verificable decide: defensas contra agentes de IA que atacan, una app que mide el cielo y los mercados con caracteres, y herramientas de datos que no se engañan con sus propias cifras.

🥈 **2.º puesto en la hackatón DefAcc 2026 de AI Safety Colombia** con DEDALUS. La mayoría de mi trabajo es privado; aquí abajo ves cuánto se mueve cada día y de qué se trata.

### [DEDALUS: el laberinto que atrapa agentes de IA →](https://github.com/AISAFETY-HACKATON-DEDALO/DEDALUS)
### [allocation-frontier: por qué falla Markowitz, medido →](https://github.com/sfgamut/allocation-frontier)
### [El mapa de todos mis proyectos ↓](#la-red)

### Ahora mismo

<!-- ACTIVIDAD:INICIO -->
**125 commits en 5 proyectos** en los últimos 30 días.

| Proyecto | Commits | Último |
|---|---:|---|
| SATOR · todo lo medible | ▰▰▰▰▰▰▰▰▰▰ 95 | 2026-12-10 |
| REFRA · identidad visual | ▰▰ 17 | 2026-11-18 |
| DENDRA · espectros a estructuras | ▰ 7 | 2026-12-10 |
| HDEF · laboratorio de defensa | ▰ 5 | 2026-11-13 |
| HTER · seguridad con agentes | ▰ 1 | 2026-11-11 |

<sub>Actualizado solo el 2026-12-11. Incluye repos privados: se ve cuánto, no qué.</sub>
<!-- ACTIVIDAD:FIN -->

### La red

Casi todo vive en privado. Este mapa muestra qué hay y cómo se conecta.

```mermaid
graph LR
  classDef pub fill:#1f6feb,stroke:#58a6ff,color:#fff
  classDef priv fill:#21262d,stroke:#8b949e,color:#c9d1d9

  IA((IA verificable))
  SEG((Seguridad))
  CIE((Ciencia y datos))
  CRE((Creación))

  HTER[HTER<br/>investigación de autorización<br/>con agentes]:::priv
  DED[DEDALUS 🥈<br/>laberinto anti-agentes]:::pub
  HDEF[HDEF · DÉDALO<br/>laboratorio previo]:::priv
  TRAMA[TRAMA<br/>harness multi-modelo<br/>para una tejedora]:::priv
  REFRA[REFRA<br/>identidad visual persistente]:::priv
  SATOR[SATOR<br/>todo lo medible,<br/>dibujado con caracteres]:::priv
  ALLOC[allocation-frontier<br/>portafolios robustos]:::pub
  DENDRA[DENDRA<br/>del espectro a la estructura]:::priv
  CANAS[CANAS<br/>selectividad oxidativa]:::priv
  CLIP[ClipAuraFarm<br/>video largo a clips]:::priv
  PV[Parque Vertical<br/>survival emergente UE5]:::priv
  INT[INTERSTICIO<br/>novela]:::priv

  SEG --- HTER & DED
  HDEF --> DED
  HTER -. gateway de modelos .- TRAMA
  IA --- HTER & TRAMA & REFRA & CLIP
  CIE --- SATOR & ALLOC & DENDRA & CANAS
  SATOR -. mercados .- ALLOC
  CRE --- PV & INT & CLIP
```

<sub>🔵 público · ⚫ privado (se describe, no se publica el código)</sub>

### Proyectos

| | Qué es | Lo que demuestra |
|---|---|---|
| 🥈 **[DEDALUS](https://github.com/AISAFETY-HACKATON-DEDALO/DEDALUS)** | Cebos que solo un atacante tocaría; al morder, su cuenta se desvía a un laberinto determinista. Oracle Autonomous DB. | Probado con 3 modelos reales: mordieron **60 de 66** veces; defensa en **0,39 ms** y **0 tokens**. 198 pruebas. |
| 📈 **[allocation-frontier](https://github.com/sfgamut/allocation-frontier)** | ¿Cuánto del fracaso de Markowitz es error de estimación? Ledoit-Wolf, RMT, Black-Litterman, Michaud, walk-forward sin fugas. | Implementaciones propias contrastadas contra sklearn como oráculo. |
| 🔒 **HTER** | Plataforma de investigación de control de acceso asistida por IA, solo en entornos propios. Gateway de modelos (Groq), plan con aprobación humana, evidencia y re-ejecución. | ~200 módulos Python, ADRs, CI con ruff + mypy. |
| 🔭 **SATOR** | App que abre cada mañana con lo que cambió: 325 años de manchas solares, el VIX leído en escala de tormentas de NOAA, y pronósticos tuyos contra Polymarket con puntaje de Brier. | Datos reales, visualización con caracteres, PWA. |
| 🧶 **TRAMA** | Harness multi-modelo (Claude, Gemini, Groq…) alrededor de una máquina tejedora: los agentes proponen, el CAD determinista verifica. | Política de costo `free_only`, "lo asumido no se vuelve hecho". |
| 🪞 **REFRA** | Motor de referente para generar fotos fieles de la misma persona. | Métrica PFR: salidas fieles y publicables / generadas. |
| 🐸 **DENDRA** | Ordenar estructuras candidatas de alcaloides a partir de espectros; caso de estudio en ranas colombianas. | Línea base por masa antes de cualquier modelo. |
| 💇 **CANAS** | Degradar melanina sin romper la queratina: una métrica de selectividad para decoloración. | Diseño experimental con ganancia mínima detectable. |
| 🎬 **ClipAuraFarm** | Video largo → clips 9:16 editados (Whisper + LLM + ffmpeg) con cola de revisión humana. | Pipeline reanudable de punta a punta. |
| 🎮 **Parque Vertical** · ✍️ **INTERSTICIO** | Un survival de comportamiento emergente en Unreal 5 y una novela en taller. | Lo que hago cuando no estoy midiendo. |

### Pulso

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sfgamut/sfgamut/output/serpiente-oscura.svg">
  <img alt="Serpiente comiéndose mis contribuciones" src="https://raw.githubusercontent.com/sfgamut/sfgamut/output/serpiente.svg">
</picture>

### Herramientas

`Python` · `Pydantic` · `pytest` · `ffmpeg` · `Whisper` · `Oracle Autonomous DB` · `JavaScript / PWA` · `Unreal Engine 5` · `Groq` · `Claude` · `Gemini`

### Hablemos

Abierto a investigación en AI safety, seguridad defensiva con agentes y herramientas de datos.
Lo más rápido: abre un issue en cualquier repo público o escríbeme (ver perfil).

