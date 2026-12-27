# Sega System 32 for Analogue Pocket — con soporte Analogizer

[English](README.md) · **Español**

[![Support on Ko-fi](https://img.shields.io/badge/Ko--fi-support%20this%20project-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/mmnbass)

<table>
<tr>
<td width="50%" align="center"><img src="analogizer/images/n64-multiplayer.jpg" alt="Arabian Fight en un CRT con mandos N64 por SNAC"><br><sub>Arabian Fight en un CRT con mandos N64 por SNAC</sub></td>
<td width="50%" align="center"><img src="analogizer/images/psx-multitap.jpg" alt="Golden Axe en un CRT con multitap PSX"><br><sub>Golden Axe en un CRT con multitap PSX</sub></td>
</tr>
<tr>
<td width="50%" align="center"><img src="analogizer/images/rad-mobile-pvm.jpg" alt="Rad Mobile en un monitor Sony Trinitron"><br><sub>Rad Mobile en un monitor Sony Trinitron</sub></td>
<td width="50%" align="center"><img src="analogizer/images/segasonic-pvm.jpg" alt="SegaSonic the Hedgehog en un monitor Sony Trinitron"><br><sub>SegaSonic the Hedgehog en un monitor Sony Trinitron</sub></td>
</tr>
</table>

Core openFPGA para Analogue Pocket que ejecuta los siguientes juegos arcade de Sega System 32 y Sega Multi 32:

| Juego | Versiones (set de MAME) |
| --- | --- |
| **Golden Axe: The Revenge of Death Adder** | Mundial, Rev B (`ga2`); EE. UU., Rev A (`ga2u`); Japón (`ga2j`) |
| **Spider-Man: The Videogame** | Mundial (`spidman`); EE. UU., Rev A (`spidmanu`); Japón (`spidmanj`) |
| **SegaSonic the Hedgehog** | Japón, Rev C (`sonic`); Japón, prototipo (`sonicp`) |
| **Alien3: The Gun** | Mundial (`alien3`); EE. UU., Rev A (`alien3u`); Japón (`alien3j`) |
| **Super Visual Football: European Sega Cup** | Rev A (`svf`); original (`svfo`) |
| **Super Visual Soccer: Sega Cup** | EE. UU., Rev A (`svs`) |
| **The J.League 1994** | Japón, Rev A (`jleague`); Japón (`jleagueo`) |
| **Dark Edge** | Mundial (`darkedge`); Japón (`darkedgej`) |
| **Burning Rival** | Mundial (`brival`); Japón (`brivalj`) |
| **Dragon Ball Z: V.R. V.S.** | Japón, Rev A (`dbzvrvs`) |
| **Holosseum** | EE. UU., Rev A (`holo`) |
| **Rad Mobile** | Mundial (`radm`); EE. UU. (`radmu`) |
| **Rad Rally** | Mundial (`radr`); EE. UU. (`radru`); Japón (`radrj`) |
| **Slip Stream** | Brasil 950515 (`slipstrm`); hispano 950515 (`slipstrmh`) |
| **Arabian Fight** | Mundial (`arabfgt`); EE. UU. (`arabfgtu`); Japón (`arabfgtj`) |
| **OutRunners** (Multi 32) | Mundial (`orunners`); EE. UU. (`orunnersu`); Japón (`orunnersj`) |
| **Jurassic Park** | Mundial, Rev A (`jpark`); Japón, Rev A, Deluxe (`jparkj`); Japón, Deluxe (`jparkja`); Japón, Rev A, Conversion (`jparkjc`) |

17 títulos arcade en 16 familias de juegos (Super Visual Football y Super Visual Soccer son una sola familia), 39 sets de ROM
nativos y 41 *Game files* (uno por set, más las dos entradas de SegaSonic English Restoration).

El juego se elige al arrancar mediante su *Game file*, que lleva el título completo y la versión, por ejemplo
`Golden Axe - The Revenge of Death Adder (US, Rev A).json`.

**Versión actual: v0.5.0** (core original) · **0.6.0** (versión Analogizer).

## Analogizer: vídeo, SNAC y controles por juego

Este fork genera `RndMnkIII.System32_Analogizer`. **En hardware se han probado el multitap PSX y Golden Axe con mandos N64; el resto puede estar sin probar.** Se descarga de la [página de releases](https://github.com/RndMnkIII/openfpga-System32/releases): descomprime el zip en la raíz de la SD. Detalles en
[analogizer/Analogizer.md](analogizer/Analogizer.md). Novedades por versión: [CHANGELOG.md](CHANGELOG.md).

### Qué admite cada juego

Todos admiten RGBS, RGsB y YPbPr a 15 kHz. No hay 480i. "31 kHz" es el doblador de líneas: SVGA con scanlines 0/25/50/75 %
y YPbPr 480p. Una salida que el bitstream no incluye cae a RGBS. "PSX 4" significa 1-2 mandos directos o 4 con multitap.

| Juego | Bitstream | Jugadores | Y/C NTSC/PAL | 31 kHz | SNAC PSX | SNAC N64 |
|---|---|---|---|---|---|---|
| Golden Axe: The Revenge of Death Adder | std | 4 | no | no | 4 | 4 (automático según `analogizer.bin`) |
| SegaSonic the Hedgehog | std | 3 | no | no | 4 | 4 (automático según `analogizer.bin`) |
| Spider-Man: The Videogame | std | 4 | no | no | 4 | 4 (automático según `analogizer.bin`) |
| Arabian Fight | std2 | 4 | no | sí | 4 | 4 |
| Alien3: The Gun | a3 | 2 | sí | sí | 4 | 4 |
| Burning Rival | fx | 2 | sí | sí | 4 | 4 |
| Dark Edge | fx | 2 | sí | sí | 4 | 4 |
| Dragon Ball Z V.R. V.S. | fx | 2 | sí | sí | 4 | 4 |
| Holosseum | fx | 2 | sí | sí | 4 | 4 |
| Super Visual Football / Soccer | fx | 2 | sí | sí | 4 | 4 |
| The J.League 1994 | fx | 2 | sí | sí | 4 | 4 |
| Jurassic Park | ana | 2 | sí | sí | 4 | 4 |
| Rad Mobile | ana | 1 | sí | sí | 4 | 4 |
| Rad Rally | ana | 1 | sí | sí | 4 | 4 |
| Slip Stream | ana | 1 | sí | sí | 4 | 4 |
| OutRunners | m32 | 2 | sí | sí | 4 | 4 |

### Cómo activar 4 jugadores (menú de operador, ejemplo: Golden Axe)

El juego viene configurado como mueble de arcade y hay que decirle que es de cuatro jugadores. Hay que cambiar **los dos**
ajustes: *Initial Players* y *Cabinet Type*.

1. En el menú del core (menú de la Pocket), activa **Operator buttons**.
2. En el mando 1 pulsa **Test**: R1 (PSX) o R (N64 y Pocket). Se abre *TEST MODE*.
3. Muévete con **Service** (L1 en PSX, L en N64 y Pocket) hasta **GAME ASSIGNMENTS** y entra con **Test**.

   <img src="analogizer/images/ga-test-mode.jpg" alt="Menú TEST MODE de Golden Axe en un CRT" width="480">

4. Pon **INITIAL PLAYERS** en **4**: llega con Service y cambia el valor con Test.
5. Pon **CABINET TYPE** en **4P**, de la misma forma.

   <img src="analogizer/images/ga-game-assignments.jpg" alt="GAME ASSIGNMENTS con Initial Players 4 y Cabinet Type 4P" width="480">

6. Elige **EXIT** y pulsa Test; en *TEST MODE*, elige **EXIT** otra vez.
7. Desactiva **Operator buttons** para jugar.

El ajuste queda en la partida guardada de ese *Game file*, así que hay que hacerlo una vez por cada versión del juego. Cierra
el core desde el menú de la Pocket para que se guarde.

Además hacen falta cuatro mandos: con SNAC, cuatro mandos N64 o PSX con multitap, y la asignación *SNAC 1-4 -> P1-P4* en
`analogizer.bin`.

### Cómo actúan la cruceta y el stick

| Código SNAC | Cruceta | Stick izquierdo |
|---|---|---|
| PSX digital (0x10, 0x11, 0x17) | dirección | hace de cruceta (DualShock en modo analógico) |
| PSX analógico (0x12, 0x13, 0x18) | dirección | eje analógico; en juegos sin control analógico **no hace nada** |
| N64 (0x15) | dirección | eje analógico; en juegos sin control analógico **no hace nada** |

El core solo lee el stick izquierdo; el derecho no se usa. El DualShock tiene que estar en modo analógico (botón ANALOG)
para que el stick responda. Ningún mando SNAC mueve los pedales analógicos ni actúa como pistola de luz.

### Mapeo de botones

En todos: moneda = **Select** (PSX) o **Z** (N64); empezar = **Start**.

| Juego | Función | PSX | N64 |
|---|---|---|---|
| Golden Axe | atacar / saltar / magia | ○ / ✕ / △ o □ | A / B / C-Izq o C-Arriba |
| Spider-Man | atacar / saltar | ○ / ✕ | A / B |
| SegaSonic | botón único | ○ | A |
| Arabian Fight | botón A / botón B | ○ / ✕ (△ y □ activan la tercera línea) | A / B |
| Alien3 | gatillo / segundo botón | ○ o Start / ✕ | A o Start / B |
| Jurassic Park | gatillo | ○ (Start no dispara) | A |
| Holosseum | botones 1-2 | ○ ✕ | A B |
| DBZ, Super Visual, J.League | botones 1-3 | □ ✕ ○ | A / C-Abajo / C-Der |
| Dark Edge | botones 1-5 | ○ ✕ △ □ L1 | A B C-Izq C-Arriba L |
| Burning Rival | puñetazos 1-3 / patadas 1-3 | □ ✕ ○ / L1 △ R1 | A, C-Abajo, C-Der / B, C-Izq, C-Arriba |
| Rad Mobile | gas / freno / luces / limpiaparabrisas | ○ / ✕ / △ / □ | A / B / C-Izq / C-Arriba |
| Rad Rally, Slip Stream | gas / freno / marcha (alterna) | ○ / ✕ / △ | A / B / C-Izq |
| OutRunners | gas / freno | ○ / **cruceta abajo** | A / **cruceta abajo** |
| OutRunners | marcha + / marcha − / música / << / >> | ✕ / △ / □ / L1 / R1 | B / C-Izq / C-Arriba / L / R |

Con **Operator buttons** activado en el menú, L1/R1 (PSX) o L/R (N64) del mando 1 son Service/Test en todos menos OutRunners
(que usa las entradas *Operator: SERVICE / TEST* del menú). En Dark Edge el jugador 1 pierde entonces los botones 5 y 6.

En Burning Rival, Dragon Ball Z, Super Visual y J.League, con mandos SNAC PSX o N64, **Service/Test son L2/R2 (PSX) o
L/R (N64)** y no quitan ningún botón de juego. Los botones de la Pocket y del Dock no cambian.

### Ejes analógicos

Necesitan un código PSX analógico (0x12, 0x13, 0x18) o N64. La cruceta funciona siempre como alternativa.

| Juego | Stick izquierdo X | Stick izquierdo Y | Cruceta |
|---|---|---|---|
| Alien3, Jurassic Park | mira horizontal (absoluta) | mira vertical (absoluta) | mueve la mira a velocidad fija |
| Rad Mobile, Rad Rally, Slip Stream, OutRunners | volante | sin uso | izquierda/derecha: el volante gira progresivamente y vuelve solo |
| SegaSonic | trackball horizontal (velocidad proporcional) | trackball vertical | trackball a velocidad máxima |

- Miras: la posición del stick es la posición de la mira; al soltarlo vuelve al centro. Zona muerta aproximada ±23 de 127.
- Volante y trackball: zona muerta de 16 sobre 127. El recorrido del stick N64 se amplía ×1,625.
- Gas y freno son todo o nada. Deja **Pedals** en *Buttons*: la opción analógica lee los gatillos de un mando del Dock.

### SNAC multitap PSX (4 jugadores)

Módulo [snac_psx_multitap.sv](analogizer/rtl/snac_psx_multitap.sv), para un multitap SCPH-1070 en el puerto 1, con el
"método 1" de psx-spx:

1. Transferencia corta `01 42 01 00 00`: el `01h` del tercer byte pide que la **siguiente** respuesta sea larga.
2. Transferencia larga de 35 bytes: `FF 80 5A` y cuatro bloques de 8 bytes (ID, `5A`, 2 de botones, 4 de ejes).
3. Alterna 1 y 2, con 4 ms entre transferencias, a 250 kHz.

Acepta ID `41h` (digital), `73h` (analógico) y `53h` (stick de vuelo); un hueco vacío queda a cero. No envía comandos de
configuración (no fuerza el modo analógico ni vibra), y necesita un mando en la ranura A. Probado en hardware con cuatro mandos.
Para cuatro jugadores, la asignación de `analogizer.bin` debe ser *SNAC 1-4 -> P1-P4*.

### Por qué hay opciones de menú que sobreescriben `analogizer.bin`

- **SNAC override** (*analogizer.bin* / *PSX multitap* / *PSX multitap analog*): los códigos `0x17` y `0x18` son propios de
  este framework y el Configurator oficial no los genera. La opción solo cambia el tipo de mando; la asignación sigue
  saliendo de `analogizer.bin`. Es necesaria para usar el multitap mientras la herramienta no escriba esos códigos; si los
  añade, se puede quitar. Para 1-2 mandos PSX o para N64 déjala en *analogizer.bin*. En el bitstream N64 de `std` se ignora
  (elegir multitap deja sin mando).
- **Analog YPbPr** (240p / 480p): no afecta al SNAC. Existe porque `analogizer.bin` no tiene un código para YPbPr a 31 kHz.

## Estado

Esta sección y las siguientes describen el core original (`mmnbass.System32`).

- **Golden Axe, Spider-Man y SegaSonic (los ocho sets):** se generan con el plugin de ROMs y funcionan en hardware (Analogue
  Pocket con Dock). El juego a dos jugadores está verificado en hardware en Golden Axe, Spider-Man y SegaSonic the Hedgehog (Rev C).
- **Alien3: The Gun (nuevo en v0.3.0):** las tres versiones regionales se han probado en Analogue Pocket. El core admite
  apuntar con cruceta, mando analógico y ratón USB del Dock, también a dos jugadores.
- **SegaSonic the Hedgehog en el Dock (nuevo en v0.3.1):** los sticks analógicos y un ratón o trackball USB controlan el
  trackball; probado en hardware con mandos DualSense y un ratón USB, incluido el juego a tres.
- **Super Visual Football / Soccer, The J.League 1994, Dark Edge, Burning Rival y Dragon Ball Z: V.R. V.S. (nuevos en v0.4.0,
  diez sets):** probados en hardware con Dock en dos compilaciones de prueba. La segunda lleva el `fx.rbf_r` publicado; la primera
  solo difería en cómo llegan L / R al menú de operador. Todos los sets llegaron a la partida y admitieron moneda desde cada mando.
  Los controles a dos jugadores se comprobaron en Dark Edge, Burning Rival, Dragon Ball Z, Super Visual Football, Super Visual
  Soccer y The J.League 1994 (una versión de cada); el menú de operador y los ajustes de monederos en Dark Edge, Burning Rival,
  Dragon Ball Z y los de fútbol; la conservación de los ajustes tras apagar en Dark Edge (Mundial), Burning Rival (Mundial),
  Dragon Ball Z y un juego de fútbol. Golden Axe y Alien3 se volvieron a comprobar con la compilación publicada.
- **SegaSonic the Hedgehog English Restoration (nuevo en v0.4.1):** dos entradas opcionales, *SegaSonic the Hedgehog (English
  Restoration)* y *(English Restoration, SatAM Robotnik)*, junto a las japonesas, que no cambian. El generador de ROMs crea sus
  imágenes de programa a partir de tu propio set rev. C activando los diálogos en inglés (y, en la segunda, los gráficos
  occidentales de Robotnik) que quedaron sin usar en esa ROM (ver Créditos). Son variantes de localización restauradas, no volcados
  de una edición internacional oficial. Se conservan las voces japonesas originales. Cada entrada tiene su propia partida guardada;
  tiles, sprites, sonido y bitstream son los de la rev. C. Sonic, Ray y Mighty, sus animaciones y la jugabilidad no cambian. La
  entrada SatAM muestra a Robotnik en lugar de Eggman (cabina, escenas, fin de partida, mapa de la isla, final) y su frase de la
  explosión de agua nombra a Robotnik. Ambas arrancan y se juegan en hardware; los controles, el multijugador y los ajustes de
  operador son los de la rev. C, con la misma configuración. No observado en las pruebas: los cuadros de texto del final, la sala de
  control final y el mapa de la isla.
- **Nuevos en v0.5.0: Holosseum, Jurassic Park, Rad Mobile, Rad Rally, Slip Stream, Arabian Fight y OutRunners**, con sus
  versiones regionales. Los siete juegos, y todas las versiones regionales, se han jugado en hardware con Dock. El core tiene seis
  bitstreams, tres de ellos nuevos en v0.5.0. Cada *Game file* selecciona el bitstream que necesita su juego, y varios lo comparten:
  Holosseum usa `fx.rbf_r`; Jurassic Park y los tres juegos de conducción de System 32, `ana.rbf_r`; Arabian Fight, `std2.rbf_r`; y
  OutRunners, `m32.rbf_r`. El cambio entre juegos de los seis bitstreams se probó en hardware.

  Comprobado en hardware:
  - **Jurassic Park:** dos jugadores con su propia mira y gatillo. Con monederos INDIVIDUAL (y con el ajuste de fábrica), la
    moneda y Start de cada mando van a su jugador; con monederos COMMON, una moneda de cualquier mando permite empezar a
    cualquiera. En todos los ajustes, la mira y el gatillo de cada jugador siguen solo a su mando. El ratón solo maneja al
    jugador 1 (botón central = moneda, botón derecho = Start), con *Controller 1 + mouse* en *Shares P1* o *Plays P2*. Las tres
    versiones japonesas arrancan y se juegan.
  - **Rad Mobile, Rad Rally y Slip Stream:** los controles, el ajuste *Pedals* en ambos modos (*Buttons* y *Analog*) y
    *Pedal range*, conservados ambos tras apagar.
  - **Holosseum:** dos jugadores.
  - **Arabian Fight:** dos jugadores, con los ajustes de monederos COMMON e INDIVIDUAL y su menú de operador.
  - **OutRunners:** los cuatro modos de pantalla, dos jugadores lado a lado, el menú de operador y el ajuste *Screen Mode*
    conservado tras apagar.
  - **Versiones regionales** (Jurassic Park Japón x 3, Rad Mobile EE. UU., Rad Rally EE. UU. y Japón, Slip Stream hispano,
    Arabian Fight EE. UU. y Japón, OutRunners EE. UU. y Japón): cada una arranca en su región y se juega con moneda y Start del
    mando 1; el menú de operador se abrió en una versión de Jurassic Park, Rad Mobile, Arabian Fight y OutRunners; la pantalla de
    aviso de OutRunners (Japón) se comprobó en modo lado a lado.

  Verificado en simulación (aún no observado en hardware): las comprobaciones de multijugador y monederos de las versiones
  regionales frente a su juego principal, donde aplica (INDIVIDUAL: la moneda de cada mando solo da crédito a su jugador; COMMON:
  los créditos se comparten y los controles de cada jugador siguen solo a su mando), Arabian Fight a tres y cuatro jugadores, y
  el guardado y restauración de las tablas de récords.

- **Sega Multi 32 (nuevo en v0.5.0):** OutRunners es el primer juego Multi 32 del core. Multi 32 es la versión de dos pantallas de
  System 32: una placa maneja dos monitores, uno por jugador. El core muestra una pantalla o las dos lado a lado (ver Controles).
- **Tres o cuatro jugadores:** SegaSonic the Hedgehog a tres se ha jugado en hardware (v0.3.1); las demás configuraciones de tres
  y cuatro jugadores, incluida la de Arabian Fight, están validadas en simulación, aún no en hardware. Se agradecen pruebas.
- **Ajustes de operador:** el menú de operador (test) de cada juego es accesible desde el menú del core, así que el tipo de mueble
  y los monederos (comunes o individuales) se ajustan como en la placa original; el core los respeta. Cada set empieza con sus
  ajustes de fábrica.
- **Récords:** se conservan entre sesiones en Spider-Man, SegaSonic the Hedgehog (Rev C) y Alien3: The Gun (su TOP 15),
  verificado en hardware. Dark Edge, Burning Rival, Rad Mobile, Rad Rally, Slip Stream, Arabian Fight y OutRunners (todas sus
  versiones) guardan su clasificación por el mismo mecanismo; está verificado en simulación (guardar y restaurar), aún no en
  hardware. Golden Axe y el prototipo de SegaSonic no conservan tabla propia; no se ha encontrado ninguna en los de fútbol,
  Dragon Ball Z ni Holosseum. Jurassic Park no tiene: no muestra puntuación y, en MAME, completar la partida deja intactos su
  EEPROM y todos los bloques de RAM candidatos, en todas las versiones.
- **Otros juegos de System 32 y Multi 32:** no están soportados por ahora, pero se están investigando.

### Limitaciones conocidas

- **Récords de los juegos añadidos desde v0.4.0** (Dark Edge, Burning Rival y los de v0.5.0 con tabla): el guardado y la
  restauración están verificados en simulación, aún no en hardware.
- **Tres o cuatro jugadores** en Golden Axe, Spider-Man y Arabian Fight están verificados en simulación, aún no en hardware.
- **Arabian Fight (EE. UU.)** necesita dos créditos para empezar con el ajuste de fábrica (CREDIT TO START: 2 CREDITS en su menú
  COIN ASSIGNMENTS), como la placa estadounidense original; con una moneda muestra CREDIT 1 y espera la segunda. El ajuste se
  puede cambiar en el menú de operador.
- **OutRunners:** dos jugadores en una Pocket con Dock. No se pueden enlazar dos muebles (ni dos Pockets).
- **Rad Mobile, Rad Rally y Slip Stream** se juegan como muebles de un solo jugador; el multijugador con muebles enlazados de Rad
  Rally aún no está soportado.
- **Cruceta en el Dock:** a veces la cruceta de un segundo mando del Dock puede no responder aunque sus demás botones sí
  (observado en Holosseum).
- **Cambio entre juegos con distinta configuración de entradas:** las entradas pueden comportarse de forma inesperada (observado
  al pasar de Jurassic Park, con *Controller 1 + mouse* en *Plays P2*, a Rad Mobile).
- Si ocurre alguna de las dos cosas, apaga y enciende la Pocket y el Dock.

## Instalación

Estos pasos instalan el core original. Para la versión Analogizer usa el zip de
[nuestra página de releases](https://github.com/RndMnkIII/openfpga-System32/releases) y sus carpetas
`RndMnkIII.System32_Analogizer`; las imágenes de ROM se generan igual.

1. **Instala el core.**

   **Con pupdate o Pocket Sync:** instala o actualiza Sega System 32 (`mmnbass.System32`) desde la openFPGA Library como
   cualquier otro core y sigue con el paso 2.

   **A mano:** descomprime `mmnbass.System32_0.5.0.zip` y copia sus carpetas (`Cores`, `Platforms`, `Assets`) a la raíz de la SD,
   **combinándolas** con las que ya haya. Nunca reemplaces las carpetas `Cores`, `Platforms` o `Assets`: eso borra tus otros cores
   y sus archivos. En macOS, mantén Option al arrastrar y elige **Combinar** (nunca **Reemplazar**). En Windows y Linux el
   explorador combina las carpetas; si pregunta por archivos sueltos, puedes reemplazarlos. El zip añade:

   - `Cores/mmnbass.System32/`
   - `Platforms/segas32.json` y `Platforms/_images/segas32.bin`
   - `Assets/segas32/common/`: el README y el archivo de configuración de cada set (`<set>_u1cfg.bin`)
   - `Assets/segas32/mmnbass.System32/`: un *Game file* por set

2. **Genera las imágenes de ROM** a partir de tus propios sets de MAME. No se incluyen ni se incluirán. Tú aportas los zips que
   tengas (`ga2.zip`, `ga2u.zip`, `ga2j.zip`, `spidman.zip`, `spidmanu.zip`, `spidmanj.zip`, `sonic.zip`, `sonicp.zip`,
   `alien3.zip`, `alien3u.zip`, `alien3j.zip`, `svf.zip`, `svfo.zip`, `svs.zip`, `jleague.zip`, `jleagueo.zip`, `darkedge.zip`,
   `darkedgej.zip`, `brival.zip`, `brivalj.zip`, `dbzvrvs.zip`, `holo.zip`, `radm.zip`, `radmu.zip`, `radr.zip`, `radru.zip`,
   `radrj.zip`, `slipstrm.zip`, `slipstrmh.zip`, `arabfgt.zip`, `arabfgtu.zip`, `arabfgtj.zip`, `orunners.zip`, `orunnersu.zip`,
   `orunnersj.zip`, `jpark.zip`, `jparkj.zip`, `jparkja.zip`, `jparkjc.zip`). El zip del core ya trae los archivos de
   configuración; el plugin (o `build_roms.py`) crea cuatro imágenes de ROM por set y, en Alien3, Rad Mobile o Rad Rally, su
   EEPROM de fábrica (ver abajo).

   **Recomendado: el [plugin Sega System 32 ROMs](https://github.com/mmnbass/pocket-plugin-System32)** para pupdate y Pocket
   Sync. Genera las imágenes directamente en la SD, con las mismas comprobaciones que `build_roms.py` y el mismo resultado byte a
   byte, sin Python ni terminal. El core lo recomienda: pupdate (5.9.0 o posterior) ofrece instalarlo al instalar el core por
   primera vez, y Pocket Sync (7.1 o posterior) lo muestra entre los plugins sugeridos. pupdate no vuelve a preguntar al
   actualizar; instálalo como en el paso 2.

   1. Copia tus zips en `Assets/segas32/common/` de la SD. Un set regional separado (*split*) necesita además el zip de su set
      padre (`ga2.zip` para Golden Axe, `spidman.zip` para Spider-Man, `alien3.zip` para Alien3, `svf.zip` para los de fútbol y
      J.League, `darkedge.zip` para Dark Edge, `brival.zip` para Burning Rival, `radm.zip` para Rad Mobile, `radr.zip` para Rad
      Rally, `slipstrm.zip` para Slip Stream, `arabfgt.zip` para Arabian Fight, `orunners.zip` para OutRunners, `jpark.zip` para
      Jurassic Park).
   2. Instala el plugin:
      - **pupdate:** abre **Plugins**, elige **Install from GitHub...** e introduce `mmnbass/pocket-plugin-System32`.
      - **Pocket Sync:** abre **Plugins**, elige **Add Plugin** e introduce `https://github.com/mmnbass/pocket-plugin-System32`.

      ¿Ya lo tienes? Actualízalo a v0.5.0 (se instala desde la última release del plugin): en pupdate, **Plugins** >
      **Check for plugin updates**; en Pocket Sync, desde su página **Plugins**. Las imágenes ya verificadas no se regeneran.
   3. Ejecuta **Sega System 32 ROMs** (plugin v0.5.0 o posterior para los juegos nuevos de v0.5.0; v0.4.1 o posterior para
      SegaSonic English Restoration; v0.4.0 o posterior para los de v0.4.0; v0.3.0 o posterior para Alien3). Escribe las imágenes
      en `Assets/segas32/common/` e informa de cada juego como escrito y verificado, ya instalado y verificado, o no generado (con
      las partes que faltan; un set cuyas partes pertenecen todas a otro recién generado con los mismos archivos, como `jparkj`
      dentro de `jparkjc.zip`, recibe una nota). Solo escribe las imágenes de ROM y las EEPROM de fábrica (Alien3, Rad Mobile, Rad
      Rally): los archivos de configuración vienen en el zip del core, no los borres.

   **Alternativa manual: `build_roms.py`.**

   1. Instala Python 3.8 o posterior desde [python.org/downloads](https://www.python.org/downloads/) si no lo tienes (en Windows,
      mantén la opción que instala el lanzador `py`).
   2. Descarga `build_roms.py` de la página de la release. Ponlo en una carpeta junto a tus zips (y, para un set separado, el zip
      del padre, como en el plugin).
   3. Abre un terminal en esa carpeta. En macOS, abre Terminal, escribe `cd ` (con espacio), arrastra la carpeta a la ventana y
      pulsa Intro. En Windows, pulsa en la barra de direcciones del Explorador, escribe `cmd` y pulsa Intro. En Linux, abre un
      terminal en la carpeta. Ejecuta indicando los zips que tengas. Por ejemplo, para Golden Axe (EE. UU.), Spider-Man (Mundial),
      SegaSonic (Rev C, que también da las dos imágenes de English Restoration) y Alien3 (Mundial y EE. UU.; `ga2u.zip` y
      `alien3u.zip` pueden ser sets separados, por eso se indican también `ga2.zip` y `alien3.zip`):

      macOS / Linux:

      ```
      python3 build_roms.py --out roms ga2.zip ga2u.zip spidman.zip sonic.zip alien3.zip alien3u.zip
      ```

      Windows:

      ```
      py build_roms.py --out roms ga2.zip ga2u.zip spidman.zip sonic.zip alien3.zip alien3u.zip
      ```

      Solo Alien3: `python3 build_roms.py --out roms alien3.zip alien3u.zip alien3j.zip` (Windows: `py` en lugar de `python3`).

   4. En la SD, abre **Assets**, **segas32**, **common**. Copia los `.bin` de tu carpeta `roms` (cuatro por set, más
      `<set>_eeprom.bin` en Alien3, Rad Mobile o Rad Rally y, de `sonic.zip`, `sonic_en_main.bin` y `sonic_enr_main.bin` para los
      dos *Game files* de English Restoration) en esa carpeta **common**, junto a `README.txt` y los `_u1cfg.bin`. No en
      `segas32`: el core solo busca en `common`.

   - Sirven sets *merged*, *split* y *non-merged*: cada parte se busca por su CRC32.
   - La herramienta comprueba cada parte y compara cada imagen con su referencia validada (SHA-256).
   - No escribe nada de un juego si no son correctas sus cuatro imágenes.
   - Las partes ausentes o erróneas se listan con nombre, tamaño y CRC32.
   - Solo necesita la biblioteca estándar de Python: ni más instalaciones ni una copia de este repositorio.

   **Rad Rally:** algunos sets `radr` traen otros volcados de dos de sus partes (epr-14109 / epr-14110) y las herramientas las
   dan por ausentes. Los volcados de MAME de esas dos partes están también en el set `radm`: pon `radm.zip` junto a `radr.zip` (o
   indica ambos a `build_roms.py`).

   **Rad Mobile y Rad Rally** reciben además la EEPROM de fábrica de su set, con su nombre: `radm_eeprom.bin`,
   `radmu_eeprom.bin` (EE. UU.), `radr_eeprom.bin`, `radru_eeprom.bin` (EE. UU.) y `radrj_eeprom.bin` (Japón); las versiones
   regionales llevan el contenido de su set padre. Solo se usa mientras no haya partida guardada; sin ella, la instalación
   empieza como una placa con la EEPROM borrada.

   **EEPROM de fábrica de Alien3.** Los sets de Alien3 de MAME contienen la EEPROM de una placa calibrada. El plugin y
   `build_roms.py` la escriben desde tu set como `<set>_eeprom.bin` (`alien3_eeprom.bin`, `alien3u_eeprom.bin` o
   `alien3j_eeprom.bin`), comprobada contra el archivo de referencia. El core solo la usa mientras no haya partida propia, así que
   tus ajustes y calibración nunca se sustituyen. Sin ella, las miras no sirven hasta ejecutar GUN ADJUSTMENT en el menú de
   operador del juego.

3. **Juega.** En la Pocket, abre **Sega System 32** y elige un *Game file*. Para cambiar de juego, carga otro desde el menú del core.

### Actualizar desde v0.4.1, v0.4.0, v0.3.1 o v0.3.0

Combina las carpetas del zip nuevo en la tarjeta. v0.5.0 sustituye a la versión anterior: mismo core, misma entrada en la
Library. Añade tres bitstreams (`ana.rbf_r`, `std2.rbf_r`, `m32.rbf_r`) y, respecto a v0.4.1, 18 *Game files* (v0.4.1 tiene 23,
v0.5.0 tiene 41) con sus 18 archivos de configuración, y actualiza los textos, los ajustes del core y los tres bitstreams
anteriores. Los *Game files* y configuraciones anteriores no cambian, byte a byte, y se conservan tus imágenes de ROM, partidas,
récords y ajustes del menú (comprobado comparando archivos al instalar sobre v0.4.1, v0.4.0, v0.3.1 y v0.3.0). Para jugar a los
nuevos, actualiza el plugin de ROMs a v0.5.0 (o usa el `build_roms.py` de esa release); las imágenes existentes no se tocan y solo
se generan las nuevas. Las nuevas opciones de menú (*Pedals*, *Pedal range*, *OutRunners Screen Mode*) empiezan por defecto.

Las secciones siguientes describen las actualizaciones anteriores, como referencia.

### Actualizar de v0.4.0 a v0.4.1

Combina las carpetas del zip nuevo. v0.4.1 añade dos *Game files* (SegaSonic English Restoration) y actualiza los textos; los
bitstreams, los demás *Game files* y las configuraciones no cambian, y se conservan ROMs, partidas y ajustes. Para añadir las dos
imágenes de programa, pon tu set `sonic` completo en `Assets/segas32/common` y ejecuta el plugin v0.4.1: añade las dos nuevas y
conserva las verificadas (en una tarjeta con todas las de v0.4.0, solo escribe esas dos). Con el `build_roms.py` de esa release,
genera `sonic` en una carpeta vacía (`--out`) y copia solo `sonic_en_main.bin` y `sonic_enr_main.bin` a `Assets/segas32/common`
(apuntando a la tarjeta, rechaza el set porque las cuatro imágenes rev. C ya existen).

### Actualizar de v0.3.1 o v0.3.0 a v0.4.0

Combina las carpetas igual (puedes reemplazar archivos sueltos). v0.4.0 sustituye a la anterior: mismo core, misma entrada. Añade
un tercer bitstream (`fx.rbf_r`), diez *Game files* y sus configuraciones; los once anteriores, sus configuraciones y los dos
bitstreams previos no cambian, byte a byte. Se conservan ROMs, partidas, récords y ajustes. Para los juegos nuevos, actualiza el
plugin a v0.4.0 (o usa el `build_roms.py` de esa release); solo se generan las imágenes nuevas.

### Actualizar desde v0.2.0

Combina las carpetas igual. v0.3.0 sustituye a v0.2.0: mismo core, misma entrada. Los ocho *Game files* de v0.2.0 se reemplazan
por otros con el mismo nombre (ahora seleccionan su compilación del core de forma explícita); los nombres de imágenes,
configuraciones y partidas no cambian, así que no hay que renombrar, borrar ni regenerar nada, y se conservan ajustes y récords.
Las nuevas opciones (*Mouse speed*, *Controller 1 + mouse*) empiezan por defecto. Para añadir Alien3, genera sus imágenes con el
plugin v0.3.0 (o el `build_roms.py` de esa release). La actualización desde v0.2.0 se probó en hardware; los ajustes y récords se
conservaron.

### Actualizar desde v0.1.0

Primero haz copia de tus partidas: copia `Saves/segas32/mmnbass.System32/` de la SD al ordenador. Después combina las carpetas y:

- **Borra los *Game files* antiguos** `ga2u.json` y `spidman.json` de `Assets/segas32/mmnbass.System32/` si siguen ahí; si no,
  esos juegos aparecen dos veces.
- **Conserva tus imágenes de ROM y partidas.** Los nombres de las imágenes no cambian. Las partidas ahora se llaman como los
  *Game files* nuevos: para conservar la EEPROM de tus partidas v0.1.0, renómbralas en `Saves/segas32/mmnbass.System32/`:

  | Archivo antiguo | Archivo nuevo |
  | --- | --- |
  | `Saves/segas32/mmnbass.System32/ga2u.sav` | `Saves/segas32/mmnbass.System32/Golden Axe - The Revenge of Death Adder (US, Rev A).sav` |
  | `Saves/segas32/mmnbass.System32/spidman.sav` | `Saves/segas32/mmnbass.System32/Spider-Man - The Videogame (World).sav` |

  Las partidas v0.1.0 solo contienen la EEPROM del juego, sin récords. Renombra cada una solo al nombre de su propio set; nunca la
  copies a otro set regional.

## Controles

| Pocket | Juego |
| --- | --- |
| Select | Moneda |
| Start | Empezar / unirse (Alien3: también gatillo) |
| A | Botón 1 (Golden Axe: atacar; SegaSonic: el botón; Alien3: gatillo, mantenlo para disparo continuo) |
| B | Botón 2 (Golden Axe: saltar; Alien3: segundo botón del arma) |
| X | Botón 3 (Golden Axe: magia) |
| Y | Botón 3 (Golden Axe); botón 4 en los juegos nuevos de v0.4.0 |
| Cruceta | Mover (SegaSonic: hace rodar el trackball; Alien3: mueve la mira) |
| L / R | Service / Test en el mando 1 con **Operator buttons** activado en el menú del core; si no, botones 5 / 6 en los juegos nuevos de v0.4.0 |

- Con el Dock, los mandos 1-4 son los jugadores 1-4. En portátil solo juega el jugador 1.
- **SegaSonic the Hedgehog** en el Dock (nuevo en v0.3.1):
  - **Stick analógico:** el stick izquierdo de cada mando mueve el trackball de su jugador (mandos 1-3 = jugadores 1-3). Poco
    recorrido rueda despacio y a fondo rápido, en cualquier dirección; la cruceta tiene prioridad mientras se pulsa.
  - **Ratón o trackball USB (Dock):** mueve el trackball del jugador 1, así que se puede jugar solo con el ratón. Botón izquierdo
    = botón del juego, derecho = empezar / unirse (jugador 1), central = moneda (jugador 1).
  - **Mouse speed** (menú del core): *Slow*, *Normal* (por defecto, uno a uno), *Fast* o *Very fast*. Es un ajuste común con
    Alien3 y Jurassic Park. Cámbialo con el ratón quieto: cambiarlo en movimiento puede interrumpirlo un momento.
  - **Montaje:** conecta mandos y ratón antes de lanzar el core; el Dock decide qué mando es cada jugador. Si los cambias, vuelve
    al menú de la Pocket y lanza el core otra vez. El ratón se probó en el puerto USB trasero izquierdo del Dock.
- **Alien3: The Gun** admite dos jugadores (mandos 1 y 2). En portátil, los controles de la Pocket son el jugador 1 y la cruceta apunta.
  - **Mandos:** la cruceta apunta; también el stick izquierdo de un mando analógico en el Dock.
  - **Ratón USB (Dock):** apunta para el jugador 1. Botón izquierdo = gatillo, derecho = segundo botón del arma. Conéctalo al
    puerto USB trasero izquierdo (configuración probada).
  - **Mouse speed** (menú del core): *Slow*, *Normal* (por defecto), *Fast* o *Very fast*, se conserva (común con SegaSonic y
    Jurassic Park).
  - **Controller 1 + mouse** (menú del core), para usar ratón y mando a la vez en el Dock: *Shares P1* (por defecto: ambos
    controlan al jugador 1) o *Plays P2* (el mando 1 es el jugador 2 y el ratón el jugador 1); se conserva.
  - **Solo mandos, sin ratón:** deja *Controller 1 + mouse* en *Shares P1*. *Plays P2* está pensado para ratón y mando juntos;
    solo con mandos puede mover el mando 1 al jugador 2.
  - El alineado de las miras es el GUN ADJUSTMENT del propio juego, en su menú de operador.
- Si un dispositivo del Dock deja de responder, o la mira del ratón se queda pegada a un borde, apaga y enciende el Dock; el juego
  puede seguir en marcha. En las pruebas esto resolvió ambos casos: una mira de ratón pegada al borde izquierdo que no se había
  arreglado saliendo y relanzando el core, y un mando y un ratón que dejaron de responder mientras los controles de la Pocket
  (sin Dock) seguían funcionando.
- **Super Visual Football / Soccer, J.League, Dark Edge, Burning Rival, Dragon Ball Z** (nuevos en v0.4.0): dos jugadores (mandos
  1 y 2). A, B, X, Y, L, R son los botones 1-6 del juego en su orden (Dark Edge usa cinco, Burning Rival seis). Con **Operator
  buttons** desactivado (por defecto en cada arranque), L y R son botones de juego; activado, L del mando 1 es Service y R es Test,
  como en los demás, y L y R del mando 2 siguen siendo de juego. Las opciones **Operator: SERVICE** y **Operator: TEST** hacen lo
  mismo que una pulsación de L o R; funcionan en estos juegos y en los de v0.5.0, y no hacen nada en el resto.
- **Holosseum** (nuevo en v0.5.0): dos jugadores; A, B, X, Y, L, R son los botones del juego en su orden, como en los de v0.4.0.
- **Rad Mobile, Rad Rally, Slip Stream** (nuevos en v0.5.0): un jugador (el multijugador con muebles enlazados de Rad Rally aún no
  está soportado). Stick izquierdo o cruceta = volante, A = gas, B = freno, X = luces (Rad Mobile) o marcha (Rad Rally, Slip
  Stream: cada pulsación alterna corta / larga), Y = limpiaparabrisas (Rad Mobile).
- **Arabian Fight** (nuevo en v0.5.0): hasta cuatro jugadores (mandos 1-4), cruceta y A / B; los monederos siguen los ajustes del
  juego. A dos jugadores está probado en hardware; a cuatro (ajuste de mueble 4P) está verificado en simulación, aún no en hardware.
- **Jurassic Park** (nuevo en v0.5.0): dos jugadores (mandos 1 y 2), cada uno con su mira. Cruceta o stick izquierdo = apuntar,
  A = gatillo. Un ratón USB en el Dock apunta para el jugador 1: izquierdo = gatillo, derecho = Start, central = moneda, así que se
  puede jugar solo con el ratón. **Mouse speed** (común con Alien3 y SegaSonic) y **Controller 1 + mouse** funcionan como en Alien3.
- **OutRunners** (nuevo en v0.5.0, Sega Multi 32): dos jugadores, cada uno con su pantalla (mando 1 = jugador 1, mando 2 =
  jugador 2). A = gas, cruceta abajo = freno, stick izquierdo o cruceta = volante, B / X = subir / bajar marcha, Y = música,
  L / R = botones << / >>.
  - **OutRunners Screen Mode** (menú del core): *P1 full* (por defecto: pantalla del jugador 1), *P2 full*, *Side by side 8:3* o
    *Side by side 4:3* (ambas pantallas juntas). Se conserva.
    OutRunners (Japón) dibuja su aviso inicial a mayor resolución, así que en los modos lado a lado esa pantalla (unos 9 segundos
    tras arrancar) se muestra solo como pantalla del jugador 1; el modo lado a lado vuelve al terminar.
- **Pedals** y **Pedal range** (menú del core, juegos de conducción: Rad Mobile, Rad Rally, Slip Stream, OutRunners):
  - **Pedals:** *Buttons* (por defecto, opción desactivada): solo botones. A = gas en los cuatro; freno = B en Rad Mobile, Rad
    Rally y Slip Stream, cruceta abajo en OutRunners (donde B sube marcha). *Analog* (activada): el gatillo derecho de un mando del
    Dock es gas proporcional y el izquierdo freno proporcional; los botones siguen funcionando (cuenta el mayor de los dos).
  - **Pedal range:** a fondo al 75 % del recorrido (por defecto), al 100 %, al 50 % o al 25 %. Indica cuánto hay que apretar el
    gatillo para gas o freno a fondo; los valores bajos convienen a gatillos de poco recorrido. Ambos ajustes se conservan.
- Un teclado o ratón en el Dock no es un jugador: en Golden Axe (EE. UU.) y Spider-Man (EE. UU.) ya no llega a los jugadores 3 y 4
  (corregido en v0.3.0).
- El juego se pausa mientras el menú de la Pocket está abierto.
- **Comportamiento conocido:** a veces la cruceta de un segundo mando del Dock puede no responder aunque sus botones sí (observado
  en Holosseum), y las entradas pueden comportarse de forma inesperada al cambiar entre juegos con distinta configuración
  (observado al pasar de Jurassic Park, con *Controller 1 + mouse* en *Plays P2*, a Rad Mobile). En ambos casos, apaga y enciende
  la Pocket y el Dock.
- **Menú de operador:** en el menú del core activa *Operator buttons*; R (Test) en el mando 1 abre el menú de test del juego,
  donde se ajustan el tipo de mueble y los monederos. Dentro, L mueve el cursor y R selecciona. Para volver, elige EXIT (desde un
  submenú, EXIT vuelve primero al menú principal; elige EXIT también allí). En el prototipo de SegaSonic los botones van al revés:
  R mueve, L selecciona. Desactiva *Operator buttons* para jugar.
- **Al salir del menú de operador** (Spider-Man, SegaSonic Rev C y Alien3, que guardan récords): deja que el juego funcione unos
  segundos antes de abrir el menú de la Pocket o salir. Abrirlo mientras el juego se reinicia puede hacer que pierda los récords
  guardados y conserve la tabla de fábrica.
- **Partidas:** una por *Game file*: los ajustes de operador y, en Spider-Man, SegaSonic (Rev C), Alien3, Dark Edge, Burning
  Rival, Rad Mobile, Rad Rally, Slip Stream, Arabian Fight y OutRunners, la tabla de récords (desde Dark Edge: verificado en
  simulación, aún no en hardware).
- Spider-Man puede reasignar los créditos existentes al cambiar el tamaño del mueble con monederos individuales, igual que el
  software arcade original.

## Compilar desde el código

El core original tiene seis bitstreams; cada *Game file* selecciona el suyo y la Pocket lo carga al arrancar el juego. Los seis
se compilan desde este árbol (la compilación de la versión Analogizer está en `.github/workflows/analogizer.yml` y `analogizer/`):

| Bitstream | Juegos | Perfil | Ejecución de CI, semilla | Directorio |
| --- | --- | --- | --- | --- |
| `bitstream.rbf_r` | Golden Axe, Spider-Man, SegaSonic the Hedgehog | `std` | 50911978041, semilla 2 | `build/D2REL` |
| `a3.rbf_r` | Alien3: The Gun | `a3` | 50911765431, semilla 1 | `build/D2REL` |
| `fx.rbf_r` | Super Visual Football / Soccer, The J.League 1994, Dark Edge, Burning Rival, Dragon Ball Z: V.R. V.S., Holosseum | `fx` | 50911633639, semilla 2 | `build/XFIT` |
| `ana.rbf_r` | Rad Mobile, Rad Rally, Slip Stream, Jurassic Park | `ana` | 51167433874, semilla 1 | `build/XFIT` |
| `std2.rbf_r` | Arabian Fight | `std2` | 50932086063, semilla 1 | `build/XFIT` |
| `m32.rbf_r` | OutRunners | `m32` | 50932118832, semilla 1, conjunto de síntesis `speedmux` | `build/XFIT` |

Los seis los compiló el CI del proyecto con Intel Quartus Prime Lite 25.1std.0 (build 1129) en la imagen
`ghcr.io/nikleberg/quartus` y su imagen de dispositivo Cyclone V, fijadas por digest en
`experiments/V2-datapath-floor/toolchain.json` (clave `pocket`). El perfil elige el archivo *top*
(`experiments/U1-universal/rtl/derived/d2_core_top_<perfil>.sv`, generado por `experiments/U1-universal/prof_derive.py`; m32:
`experiments/M32-profile/rtl/derived/d2_core_top_m32.sv`, generado por `experiments/M32-profile/m32_derive.py`) y sus propios
archivos derivados, *game files* (`experiments/U1-universal/games_*/`, `experiments/M32-profile/games_m32/`) y añadidos de timing.

La configuración de release usa la plantilla de core de Analogue con dos de sus archivos APF (`apf/io_pad_controller.v`,
`apf/apf_top.v`) sustituidos por un *overlay* aditivo: una salida más que marca un sondeo de mandos completado, para que un
informe de ratón del Dock solo se tome cuando han llegado todas sus palabras. El overlay, sus diferencias exactas y sus hashes
están en `experiments/D2-pocket-top/pocket/apf_overlay/` (`OVERLAY.md`); la compilación lo verifica contra los originales de
Analogue antes de aplicarlo. No se cambia ni elimina ninguna línea de la plantilla.

El microcódigo de la CPU está fijado:

- `experiments/D2-pocket-top/reference/microcode_pin_<pin>_public.json` (pin `rel` para std y a3; en el resto, el nombre del
  perfil) registra los argumentos del generador y el SHA-256 de las tres imágenes de microcódigo. El generador del proyecto se
  niega a ejecutarse si no se reconstruyen exactamente.
- Tiene los mismos argumentos y hashes que el pin de la compilación publicada (`microcode_pin_<pin>.json`, conservado como
  referencia). Solo difieren su registro del árbol de fuentes y, en std, a3 y fx (compilados antes de que el generador
  incorporara las rutinas de m32), el SHA-256 del generador; las imágenes que produce son idénticas byte a byte.

**Solo m32:** `m32.rbf_r` se compiló antes de la recompilación de `ana.rbf_r` para Jurassic Park, que cambió el texto de un
archivo que usan ambos, `experiments/U1-universal/rtl/u1_hiscore_n.sv` (un parámetro que solo activa ana; inerte en m32). Su texto
original está en `experiments/M32-profile/fitted-source/`: cópialo sobre el archivo compartido antes de generar el proyecto m32,
mantenlo hasta compilar y comprobar el bitstream y solo entonces restaura el compartido (ver su `README.md`).
`tools/verify_release_inputs.py --profile m32` exige exactamente ese archivo sustituido.

Para un perfil (aquí ana; usa el perfil, la semilla y el directorio de su fila, y añade `--synth-set speedmux` para m32):

```
git clone --recursive https://github.com/mmnbass/openfpga-System32
cd openfpga-System32
git clone https://github.com/open-fpga/core-template build/XFIT/template && git -C build/XFIT/template checkout da3a021b1eaf742604d86d8dc9b33a6666263e6a
T=$PWD/build/XFIT/template/src/fpga
python3 experiments/D2-pocket-top/gen_d2.py build/XFIT/gen --template "$T" --config rel --rel-profile ana
python3 experiments/D2-pocket-top/pocket/prepare_quartus_d2.py build/XFIT/gen build/XFIT/seed1 --template "$T" --seed 1 \
        --microcode-pin experiments/D2-pocket-top/reference/microcode_pin_ana_public.json
python3 tools/verify_release_inputs.py --profile ana      # imprime RELEASE INPUTS IDENTICAL
# después compila build/XFIT/seed1/ga2_d2.qpf con Quartus Prime Lite, semilla 1 (experiments/V2-datapath-floor/ci_quartus.sh)
```

Usa el directorio de la fila del perfil, como hizo el CI: la referencia registra sus rutas. Compila un perfil cada vez en cada
directorio (std y a3 comparten `build/D2REL`, los demás `build/XFIT`; borra sus carpetas `gen` y `seed*` antes del siguiente).
`tools/verify_release_inputs.py` compara el proyecto preparado con la referencia de configuración del bitstream
(`experiments/D2-pocket-top/reference/d2_v050_<perfil>_config_reference.json`, creada a partir de los registros de la compilación):

- **Idéntico:** todos los archivos fuente, todos los del proyecto (incluidos los dos del overlay APF) y las tres imágenes de
  microcódigo.
- **Diferencias aceptadas:** solo las documentadas, cada una comprobada por el script y explicada en
  `experiments/D2-pocket-top/reference/v050_documented_differences.json`:
  - el nombre y hash del pin público (dos comprobaciones);
  - tres directorios comparados archivo a archivo con el árbol compilado, cuya lista el script demuestra contra su id de árbol:
    `experiments/M1-functional` (un registro de investigación sin una ruta local; en std, a3 y fx también el generador de
    microcódigo, que ganó las rutinas m32 después), `experiments/U1-universal/rtl` (sin un diagnóstico privado de lectura de
    entradas que ninguna release compila; en std, a3 y fx también los archivos añadidos por perfiles posteriores) y
    `experiments/WC-sim/rtl` (sin un *stub* de simulación que la release no lee); en ana, std2 y m32 también sus directorios de
    juegos (`experiments/U1-universal/games_ana`, `experiments/U1-universal/games_std2`, `experiments/M32-profile/games_m32`:
    *game files* de las versiones regionales y, en std2, ajustes de monederos y mueble de Arabian Fight, añadidos después; son
    datos de juego, no entradas del bitstream);
  - en std, a3 y fx: ocho scripts de generación y comprobación actualizados después para los perfiles posteriores; en std2 y m32,
    el generador de perfiles `experiments/U1-universal/prof_derive.py` (nuevo parámetro de ana). Los archivos generados, todas las
    fuentes compiladas y las imágenes de microcódigo son idénticos a los compilados;
  - en m32: `experiments/U1-universal/rtl/u1_hiscore_n.sv` sustituido por su texto de `experiments/M32-profile/fitted-source/`
    (el mismo objeto que en el árbol compilado) y el registro del proyecto de ese archivo modificado;
  - `references/s32` es el commit `e967d72d`, el único hijo de la instantánea sin historial `2b9c265d` del upstream `accd644`.
    Lleva el mismo cambio que el commit upstream del que salió la release (`accd644` sin los textos del *handshake* V25 en cinco
    archivos, `references-patches/s32/README.md`), sin una captura de diagnóstico (`verif/modelsim_romboot/dump80.png`) que nada
    compila ni lee. El script comprueba su árbol exacto, así que el resto de archivos son idénticos. Solo difieren el hash del
    commit (en el gitlink, `UPSTREAM.lock` y los registros del proyecto generado) y la URL.
- **Rutas:** la raíz de *checkout* del CI registrada en la referencia se traduce a la tuya antes de comparar.

SHA-256 de las compilaciones publicadas (`ga2_d2.rbf`, antes de invertir bits para `.rbf_r`): std `70749e7c…`, a3 `2925281c…`,
fx `2c5957b3…`, ana `058a6390…`, std2 `7213f2ba…`, m32 `8d73efd4…` (completos en `source_run.rbf_sha256` de cada referencia).

`tools/verify_release_inputs.py` comprueba solo las entradas de compilación, con independencia del Quartus instalado: compila con
la versión indicada (Quartus Prime Lite 25.1std.0, build 1129).

Varios archivos RTL de `rtl/derived/` (y `experiments/P1-pocket-top/rtl/sim_variants/s32_core_p1.sv`) se generan a partir del
upstream y de etapas anteriores con scripts de este árbol: `experiments/P1-pocket-top/make_core_variant_p1.py`,
`experiments/D2-pocket-top/make_d2_derived.py`, `experiments/U1-universal/{univ_derive,u1_sprite_derive,rel_derive,prof_derive}.py`,
`experiments/M32-profile/m32_derive.py` (desde `experiments/M32-profile/src/d2_core_top_fx_m32base.sv`) y el parche
`experiments/SP-sprite-path/rtl/derived/sp_sdram.diff`. Los archivos versionados son los que compilaron las releases. Ejecutar los
generadores en ese orden desde un clon limpio los reproduce todos, salvo una línea de comentario en cinco archivos que nombra el
commit upstream: el de la instantánea de este repositorio (`e967d72d`) en lugar de `accd644`. Por ese comentario los regenerados
no son idénticos byte a byte y `make_d2_derived.py --check` informa de una diferencia. Usa los versionados para reproducir la release.

El árbol conserva la estructura de investigación (`experiments/...`) del proyecto del que procede. Contiene los archivos que usan
la compilación de release, sus comprobaciones y su empaquetado. Donde la compilación fija un directorio completo (por ejemplo
`experiments/M1-functional`, el generador de microcódigo), se incluye entero, registros de investigación incluidos.

## Apoyo

Este core es libre y de código abierto, y siempre lo será. Si lo disfrutas y quieres apoyar su desarrollo, puedes hacerlo en
[Ko-fi](https://ko-fi.com/mmnbass) (cuenta del autor original). Las donaciones son totalmente opcionales; los informes de errores
y las pruebas en hardware son igual de bienvenidos.

## Créditos y licencia

- **Licencia:** GPL-3.0-or-later (`LICENSE`).
- **Upstream:** el modelo hardware de System 32 se basa en el core Sega System 32 de MiSTer de Meathax (`references/s32`, fijado;
  sin modificar salvo que se han quitado los textos del *handshake* V25, `references-patches/s32/README.md`; GPL-3.0). Incluye
  s80x86 (GPL-3.0), JT12 y T80.
- **Avisos de terceros:** `THIRD_PARTY_NOTICES.md`.
- **Analogizer:** soporte de RndMnkIII. El lector PSX incluye `dualshock_controller.v` (K. Degawa), de uso solo no comercial.
- **SegaSonic the Hedgehog English Restoration:** basado en la investigación de Ryou, publicada en SUDDEN DESU: "Segasonic the
  Hedgehog - Debug Tools and So Much More" (2020), https://sudden-desu.net/entry/segasonic-the-hedgehog-stage-select-and-debug-tools/.
  El artículo documenta los diálogos en inglés y los gráficos occidentales de Robotnik sin usar en la ROM japonesa rev. C y las
  modificaciones que los activan (sus *cheats* de MAME "English Patch" y "Robotnik Patch"). El generador de ROMs aplica esas
  modificaciones a tu propia imagen rev. C, con una corrección nuestra (la frase de Ray enjaulado). Se consultó el mapa de
  símbolos de la descompilación de SegaSonic de cheviman (https://github.com/cheviman/segasonic-port) para comprobar la
  cobertura. Ninguno de los dos proyectos está afiliado a este.
- **Agradecimientos:** a Jade por ayudar a probar el multijugador, a Ana y Dave por probar SegaSonic a tres en hardware, y a
  Ethan por el ratón Razer DeathAdder V2 usado para probar Alien3. A u/BeyondWorld (Reddit) por pedir SegaSonic en inglés. Y al
  proyecto MAME por el comportamiento de referencia y las definiciones de los sets.
- **Imagen de plataforma:** fotografía de un mueble Sega Astro City de "The real dog god" (Wikimedia Commons, dominio público),
  con rótulos añadidos. Fuente y conversión: `experiments/U1-universal/pkg_rel/artwork/SOURCE.md`.
- **Asistencia de IA:** Claude Code (Anthropic) escribió la mayor parte del código y la documentación de este proyecto bajo la
  dirección de mmnbass; OpenAI Codex actuó como revisor independiente de solo lectura en los puntos de control. La dirección del
  proyecto, las decisiones de diseño y la validación en hardware fueron de mmnbass. El modelo hardware de System 32 se basa en el
  trabajo de Meathax (ver Upstream).

## Aviso legal

Proyecto independiente desarrollado por la comunidad. No está afiliado, respaldado ni patrocinado por Sega, Marvel, Analogue ni
sus respectivos titulares de derechos.

- **Marcas:** Sega, System 32, Astro City, Golden Axe y SegaSonic son marcas de Sega Corporation. Spider-Man es marca de Marvel.
  Alien3 es marca de su propietario. Analogue y Analogue Pocket son marcas de Analogue Enterprises Limited. Todas pertenecen a sus
  propietarios y se usan solo para identificar el hardware y los juegos.
- **Sin ROMs:** no se incluyen imágenes de ROM ni BIOS. El usuario es responsable de obtenerlas y usarlas conforme a la ley.
