# Analog retina 4x4, rev 1

**Not yet built or tested.** Before ordering, print the board at 100% scale and check that a
real TEMT6000X01 fits its pads.

Open `analog-retina-4x4.kicad_pro` in KiCad 7 or later.

- `fab/analog-retina-4x4-gerbers.zip`: upload this to a PCB maker (2 layers, 86 x 98 mm, 1.6 mm)
- `fab/parts-list.csv`: parts to buy
- `soldering-map-back.png`: where each part goes (back view)

Supply: 3.3 V only. There is no reverse-polarity protection.

R111 = pixel 11 (row 1, column 1), part 1. Last digit: 1 sensor load, 2 mesh feed (RV),
3-6 subtractor. R501-R512 and R601-R612 are the mesh (RH). R701/R702 set VREF.

The TEMT6000X01 footprint comes from the Digi-Key KiCad library (CC BY-SA 4.0 with exception).
