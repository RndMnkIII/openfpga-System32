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

Core openFPGA para Analogue Pocket de los arcades Sega System 32 y Multi 32: Golden Axe: The Revenge of Death Adder,
Spider-Man, SegaSonic the Hedgehog, Alien3: The Gun, Super Visual Football / Soccer, The J.League 1994, Dark Edge, Burning
Rival, Dragon Ball Z: V.R. V.S., Holosseum, Rad Mobile, Rad Rally, Slip Stream, Arabian Fight, OutRunners y Jurassic Park.
Las versiones de cada juego (sets de MAME) están en el [README en inglés](README.md).

**Versión actual: 0.6.0** (versión Analogizer, basada en el core original 0.5.0).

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

## Instalación

1. **Core.** Descomprime el zip de la release en la raíz de la SD, **combinando** las carpetas `Cores`, `Platforms` y
   `Assets` con las que ya tengas, sin reemplazarlas (en macOS, arrastra con Option pulsado y elige *Combinar*).
2. **Imágenes de ROM.** No se incluyen. Se generan a partir de tus sets de MAME. Copia tus zips en `Assets/segas32/common/`
   y ejecuta el [plugin Sega System 32 ROMs](https://github.com/mmnbass/pocket-plugin-System32) desde pupdate o Pocket Sync,
   o usa `build_roms.py` (Python 3.8 o posterior):

   ```
   python3 build_roms.py --out roms ga2.zip ga2u.zip spidman.zip
   ```

   Copia los `.bin` generados a `Assets/segas32/common/`. Un set regional separado (*split*) necesita también el zip del set
   padre. Los detalles están en [Installing](README.md#installing).
3. **Configuración Analogizer.** Crea `Assets/analogizer/common/analogizer.bin` con
   [Analogizer Toolbox](https://github.com/RndMnkIII/AnalogizerToolbox).
4. **Jugar.** Abre el core en la Pocket y elige un *Game file*.

## Controles de la Pocket y del Dock

| Pocket | Juego |
| --- | --- |
| Select | moneda |
| Start | empezar / unirse (Alien3: también gatillo) |
| A / B / X | botones 1, 2 y 3 (Golden Axe: atacar, saltar, magia) |
| Cruceta | movimiento (SegaSonic: trackball; Alien3: mira) |
| L / R | Service / Test en el mando 1 con **Operator buttons** activado; si no, botones 5 / 6 donde el juego los use |

Con el Dock, los mandos 1-4 son los jugadores 1-4. Ratón USB, trackball, pedales y modos de pantalla de OutRunners:
ver [Controls](README.md#controls).

## Más información (en inglés)

[Estado y limitaciones conocidas](README.md#status) · [Actualizar desde versiones anteriores](README.md#installing) ·
[Compilar desde el código](README.md#building-from-source)

## Créditos y licencia

GPL-3.0-or-later (`LICENSE`). Core original de [mmnbass](https://github.com/mmnbass/openfpga-System32), basado en el core
System 32 de MiSTer de Meathax; soporte Analogizer de RndMnkIII. El lector PSX incluye código de K. Degawa de uso solo no
comercial. Más detalles en [Credits and license](README.md#credits-and-license).

Proyecto independiente, sin relación con Sega, Marvel ni Analogue. No se incluyen ROMs ni BIOS.
