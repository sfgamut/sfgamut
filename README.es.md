<img src="assets/banner-soev.gif" alt="Escenas reales de mis proyectos: la tejedora TRAM v5 renderizada desde su CAD, SATOR en vivo, una partida de T-Generator, los lugares, el pelaje y las telas de ANICLO, las terminales de HTER, DEDALUS, TACTO y SOEV" width="100%">

<h3 align="center">Samuel Fonseca · Bogotá, Colombia</h3>

<p align="center"><a href="README.md">English</a> · <b>Español</b></p>

<p align="center">
  <a href="https://satorplan.org"><img src="https://img.shields.io/badge/SATOR-abrir%20en%20vivo-FFD21F?style=for-the-badge&labelColor=0d1117" alt="Abrir SATOR en vivo"></a>
  <a href="https://github.com/AISAFETY-HACKATON-DEDALO/DEDALUS"><img src="https://img.shields.io/badge/DEDALUS-2.%C2%BA%20puesto%20DefAcc%202026-F05A82?style=for-the-badge&labelColor=0d1117" alt="DEDALUS, 2.º puesto DefAcc 2026"></a>
  <a href="https://github.com/sfgamut/allocation-frontier"><img src="https://img.shields.io/badge/allocation--frontier-v0.3-58A6FF?style=for-the-badge&labelColor=0d1117" alt="allocation-frontier"></a>
</p>

<p align="center">
  <a href="#destacados"><b>Destacados</b></a> ·
  <a href="#todos-los-proyectos"><b>Todos los proyectos</b></a> ·
  <a href="#la-red"><b>Mapa</b></a> ·
  <a href="#ahora-mismo"><b>Actividad</b></a>
</p>

Me gusta entender cómo funcionan las cosas y después construirlas. Últimamente eso es una app de noticias que cuenta el día como una sola historia con sus datos, un motor en Blender para una serie animada, un juego de terror, un vestidor en el celular y una defensa que atrapa agentes de IA que abusan de una cuenta válida. Casi todo vive en repos privados; esta página muestra qué hace cada uno, y una parte se puede abrir ya.

## Destacados

<table>
<tr>
<td width="50%" valign="top">
<a href="https://satorplan.org"><img src="assets/sator-live.gif" alt="SATOR grabado desde satorplan.org: noticias, pronóstico, explorar y antes" width="100%"></a>
<h3><a href="https://satorplan.org">SATOR</a> · en vivo</h3>
Las noticias de hoy como una sola historia, de un barco en Ormuz a tu cuota del banco. Pronosticas lo que viene y lleva la cuenta contra el mercado y contra NOAA. 325 años de manchas solares, satélites en 3D, la Luna y los eclipses.<br>
<sub>JavaScript · sin framework · fuentes oficiales · <a href="https://satorplan.org"><b>satorplan.org</b></a></sub>
</td>
<td width="50%" valign="top">
<img src="assets/aniclo-umbral.gif" alt="ANICLO: los mismos nueve segundos desde dos cámaras" width="100%">
<h3>ANICLO</h3>
Un motor en Blender para <i>DOBLEs</i>, una serie con look de stop motion. Genera los sets desde una planta, rueda la escena con varias cámaras y la corta en una mesa de montaje que compara versiones lado a lado. Cada cuadro exportado se comprueba contra su fuente.<br>
<sub>Blender · Python · NumPy · 159 commits en los últimos 30 días</sub>
</td>
</tr>
</table>

## Todos los proyectos

<sub>Públicos: DEDALUS y allocation-frontier. En vivo: SATOR. El resto es privado: aquí se muestra qué hace, no su código.</sub>

### Seguridad

<table>
<tr>
<td width="50%"><a href="https://github.com/AISAFETY-HACKATON-DEDALO/DEDALUS"><img src="assets/c-dedalus.png" alt="DEDALUS"></a></td>
<td width="50%"><img src="assets/c-hter.png" alt="HTER"></td>
</tr>
</table>

<details>
<summary><b>Más sobre seguridad</b></summary>

- **DEDALUS** (público). Una defensa web para cuando quien ataca es un agente de IA con una cuenta válida. Cebos que solo usaría un atacante y después un laberinto determinista: en el laboratorio, 60 de 66 corridas mordieron el cebo, y tras morder la defensa gastó 0,39 ms y ningún token. Hecho en un día con un compañero; [repo y todas las cifras](https://github.com/AISAFETY-HACKATON-DEDALO/DEDALUS).
- **HTER**. Investigación de autorización con agentes y aprobación humana: plan, aprobación, ejecución, verificación. Falla cerrado y nunca prueba contra terceros sin alcance.
- **HDEF**. El laboratorio sobre el que se construyó DEDALUS.

</details>

### Ciencia y datos

<table>
<tr>
<td width="50%"><a href="https://satorplan.org"><img src="assets/c-sator.png" alt="SATOR, en vivo en satorplan.org"></a></td>
<td width="50%"><a href="https://github.com/sfgamut/allocation-frontier"><img src="assets/c-allocation.png" alt="allocation-frontier"></a></td>
</tr>
<tr>
<td><img src="assets/c-dendra.png" alt="DENDRA"></td>
<td><img src="assets/c-canas.png" alt="CANAS"></td>
</tr>
</table>

<details>
<summary><b>Más sobre ciencia y datos</b></summary>

- **SATOR** (en vivo en [satorplan.org](https://satorplan.org)). Noticias, pronósticos y el cielo, dibujados con caracteres por sus propios datos.
- **allocation-frontier** (público). Cuánto del fracaso de Markowitz es error de estimación: Ledoit-Wolf, matrices aleatorias, Black-Litterman y un backtest walk-forward con costos reales. Pruebas y CI.
- **DENDRA**. Del espectro de masas a la estructura de un alcaloide, con las ranas venenosas de Colombia como caso.
- **CANAS**. Aclarar el pelo sin romper la queratina, medido como aclaramiento sobre daño.

</details>

### Historias y juegos

<table>
<tr>
<td width="50%"><img src="assets/c-aniclo.png" alt="ANICLO"></td>
<td width="50%"><img src="assets/c-soev.png" alt="SOEV"></td>
</tr>
<tr>
<td colspan="2" align="center"><img src="assets/c-tgen.png" alt="T-Generator" width="50%"></td>
</tr>
</table>

<details>
<summary><b>Más sobre historias y juegos</b></summary>

- **ANICLO**. Ver arriba. Los sets son edificios completos generados desde una planta (una casa, una cerrajería), así que cualquier cámara puede ir a cualquier parte.
- **SOEV**. *Physics of everything*: de una idea a un video vertical en inglés de 30 a 50 segundos, con voz, ecuaciones, simulación, sonido y montaje. Cada cifra y cada ecuación tienen fuente comprobada.
- **T-Generator**. Un juego de terror realista para PC en partidas de 7 minutos, hecho en Godot. El primer nivel, la cabaña de la Llorona, se juega de principio a fin con cuatro personajes; falta probarlo con personas.
- **INTERSTICIO**. Una novela.

</details>

### Producto e ingeniería

<table>
<tr>
<td width="50%"><img src="assets/c-tacto.png" alt="TACTO"></td>
<td width="50%"><img src="assets/c-trama.png" alt="TRAMA"></td>
</tr>
<tr>
<td><img src="assets/c-refra.png" alt="REFRA"></td>
<td><img src="assets/c-clip.png" alt="ClipAuraFarm"></td>
</tr>
</table>

<details>
<summary><b>Más sobre producto e ingeniería</b></summary>

- **TACTO**. Un vestidor en el celular: prueba una compra con la ropa que ya tienes, sobre un personaje que se mueve como tú. Por ahora, un estudio de producto de 16 páginas (dirección de arte, la app, el motor, la privacidad y una prueba de precio), experimentos 2D y seis hitos; sigue el motor móvil.
- **TRAMA**. Una máquina tejedora diseñada con varios modelos, donde lo asumido no se vuelve hecho hasta comprobarlo.
- **REFRA**. Fotos fieles de la misma persona con cualquier modelo de imagen, medidas como fieles y publicables sobre generadas.
- **ClipAuraFarm**. De un video largo a clips verticales editados: Whisper, ffmpeg y revisión humana.

</details>

## La red

<img src="assets/red.png" alt="Mapa de mis proyectos en cuatro grupos: seguridad, ciencia y datos, historias y juegos, y producto e ingeniería" width="100%">

## Ahora mismo

<!-- ACTIVIDAD:INICIO -->
<img src="assets/actividad.svg" width="100%" alt="232 commits en 7 proyectos en los últimos 30 días">

<sub>Se actualiza solo cada mañana e incluye repos privados: se ve cuánto, no qué.</sub>
<!-- ACTIVIDAD:FIN -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/sfgamut/sfgamut/output/serpiente-oscura.svg">
  <img alt="Serpiente comiéndose mi gráfica de contribuciones" src="https://raw.githubusercontent.com/sfgamut/sfgamut/output/serpiente.svg" width="100%">
</picture>

---

<p align="center"><sub>Python · JavaScript · Blender · Godot · pytest · Playwright · ffmpeg · Whisper · Oracle Autonomous DB · CAD (OpenCascade)</sub></p>
