# System 32 + Analogizer (`RndMnkIII.System32_Analogizer`)

Core based on [mmnbass.System32](https://github.com/mmnbass/openfpga-System32) v0.5.0. Game files, ROM images and controls are
the same; saves go to `Saves/segas32/RndMnkIII.System32_Analogizer/`.

**Status:** tested on hardware: the PSX multitap, and Golden Axe with N64 pads through the loader. Other features may be untested.

## What each bitstream carries

The FPGA is almost full, so not every game gets every feature.

| Bitstream | Games | Y/C | SVGA / 480p | PSX | N64 |
|---|---|---|---|---|---|
| std | Golden Axe RoDA, SegaSonic, Spider-Man | no | no | 4 | no |
| std_n64 (chosen by the loader) | the same | no | no | no | 4 |
| std2 | Arabian Fight | no | yes | 4 | 4 |
| a3 | Alien3 | yes | yes | 4 | 4 |
| fx | Burning Rival, Dark Edge, DBZ, Holosseum, Super Visual, J.League | yes | yes | 4 | 4 |
| ana | Jurassic Park, Rad Mobile, Rad Rally, Slip Stream | yes | yes | 4 | 4 |
| m32 | OutRunners | yes | yes | 4 | 4 |

RGBS, RGsB and 15 kHz YPbPr are in all of them. An output that a bitstream does not carry falls back to RGBS.

Some bitstreams are fitted with area optimisation (std, std2, m32) and their SDRAM clock output misses its I/O constraint
by up to 0.3 ns (released core: 0.002 ns). Internal timing is met. Watch for graphics or sound glitches on hardware.

A Chip32 loader (`chip32/loader.asm`) picks the bitstream: the one the game asks for, except that std becomes std_n64 when
`analogizer.bin` selects N64 pads. Change the pad type and restart the core; there is nothing to copy by hand.

## Configuration

Create `Assets/analogizer/common/analogizer.bin` with
[Analogizer Toolbox](https://github.com/RndMnkIII/AnalogizerToolbox). It selects video output, SNAC controller and assignment.

## Video

| Output | Signal |
|---|---|
| RGBS, RGsB | 15 kHz, 224p |
| YPbPr | 15 kHz, or 31 kHz with core menu *Analog YPbPr: 480p* |
| Y/C NTSC, Y/C PAL | 15 kHz. PAL is PAL60 colour, the game stays at ~60 Hz |
| SVGA scandoubler | 31 kHz, scanlines 0/25/50/75 %. The HQ2x setting works as 0 % |

- RGsB and YPbPr need the SOG switch ON.
- The 31 kHz modes are line doubled (524 lines at the game's refresh), not an exact VESA or 480p timing.
- **No 480i:** it needs a frame buffer and the core uses both PSRAM chips.
- OutRunners: the analog output shows one screen (P1 or P2 as chosen in the core menu; P1 in the side-by-side modes).

## SNAC controllers

| Type | Players |
|---|---|
| PSX / PSX analog (codes 0x10-0x13) | 1-2 |
| PSX multitap (core menu *SNAC override*) | 1-4 |
| N64 (code 0x15) | 1-4 |

The core menu *SNAC override* is for PSX multitaps and is saved between sessions: put it back on *analogizer.bin*
afterwards. std_n64 ignores it; the other bitstreams do not.

N64 ports: 1 and 2 on pin30 / pin31, 3 and 4 on bank0[4] / bank0[7], through the N64 SNAC adapter and cable harness.
**Do not connect N64 pads to cores that do not support them.**

| Pocket | N64 |
|---|---|
| A, B | A, B |
| X, Y | C-Left, C-Up |
| L2, R2 | C-Down, C-Right |
| L, R | L, R |
| Select (coin) | Z |
| Start | Start |

The analog stick drives the analog controls (SegaSonic trackball, steering, gun sights). SNAC pads have no analog pedals.
With analog codes (PSX 0x12/0x13/0x18, N64) the stick does not act as a D-pad: in games with no analog control use the
D-pad. With digital PSX codes the DualShock left stick acts as a D-pad.

### 3- and 6-button games (SNAC PSX / N64 only)

| Game button | PSX | N64 |
|---|---|---|
| 1 (punch 1) | Square | A |
| 2 (punch 2) | Cross | C-Down |
| 3 (punch 3) | Circle | C-Right |
| 4 (kick 1) | L1 | B |
| 5 (kick 2) | Triangle | C-Left |
| 6 (kick 3) | R1 | C-Up |
| Service / Test (*Operator buttons* on) | L2 / R2 | L / R |

Buttons 1-3: Dragon Ball Z, Super Visual Football / Soccer, J.League. Buttons 1-6: Burning Rival. Other games and the
Pocket / Dock controls are unchanged.

## Licence note

The PSX reader includes `dualshock_controller.v` (K. Degawa), whose header allows non-commercial use only. That condition is
not compatible with the GPL-3.0 of this core.
