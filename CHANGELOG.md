# Changelog: System 32 Analogizer (`RndMnkIII.System32_Analogizer`)

Versions are x.y.z: z for bug fixes, y for new features, x for larger changes.

## 0.6.0

First release with Analogizer, based on [mmnbass.System32](https://github.com/mmnbass/openfpga-System32) 0.5.0.

### New
- Analog video through Analogizer: RGBS, RGsB and 15 kHz YPbPr in every game; Y/C NTSC/PAL and 31 kHz (SVGA / 480p) in the
  games listed in `Analogizer.md`.
- Up to 4 SNAC pads: PSX (including multitap) and N64.
- Configuration from `analogizer.bin` (Analogizer Toolbox), with a core menu override for the PSX multitap.
- Chip32 loader: Golden Axe, SegaSonic and Spider-Man load the PSX or the N64 bitstream according to `analogizer.bin`.
- SNAC button layout for the 3- and 6-button games, with Service / Test on L2 / R2 (PSX) or L / R (N64).

### Limits
- Golden Axe, SegaSonic and Spider-Man have no Y/C and no 31 kHz output. Arabian Fight has no Y/C. There is no 480i.
- std, std2 and m32 miss the SDRAM clock output constraint by up to 0.3 ns. Internal timing is met.

### Tested on hardware
PSX multitap, and Golden Axe with N64 pads through the loader. The rest, including the new button layout, is untested.
