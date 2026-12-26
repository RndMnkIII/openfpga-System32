# System 32 + Analogizer (`RndMnkIII.System32_Analogizer`)

Core based on [mmnbass.System32](https://github.com/mmnbass/openfpga-System32) v0.5.0. Game files, ROM images and controls are
the same; saves go to `Saves/segas32/RndMnkIII.System32_Analogizer/`.

**Status: not yet tested on hardware.**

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

## Licence note

The PSX reader includes `dualshock_controller.v` (K. Degawa), whose header allows non-commercial use only. That condition is
not compatible with the GPL-3.0 of this core.
