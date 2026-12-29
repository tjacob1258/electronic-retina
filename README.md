# Electronic retina

A circuit that responds to light the way the retina's early layers do:
each pixel reports how it differs from its surroundings. Edges show up, and evenly
lit areas go quiet. This is called a **center-surround** response.

**Status:** two six-pixel versions work in simulation, and a 16-pixel PCB is designed. No
hardware has been built or tested yet.

| Version | How it works | Tested in | Result |
|---|---|---|---|
| Digital | An Arduino Uno reads six phototransistors and subtracts each pixel's neighbors in code | Tinkercad | Passed all four light patterns |
| Analog | Op-amps and a resistor mesh do the same job with no code | LTspice | Edge and even-light patterns work |
| PCB | The analog circuit as a 4 × 4 grid | KiCad | Passes electrical checks; not yet built |

## Digital version

![The digital version in Tinkercad: six light sensors in a row on a breadboard, each with a resistor, wired to the six analog inputs of an Arduino Uno.](docs/digital-circuit.png)

Each pixel outputs $D_i = v_i - \frac{v_{i-1} + v_{i+1}}{2}$, where $v_i$ is its reading
(0 to 1023). The two end pixels use their only neighbor.

With pixels 1 to 3 bright and 4 to 6 dark, the simulated Uno printed:

    0  0  505  -505  0  0

Only the two pixels beside the edge respond. Moving the edge, lighting every pixel
evenly, and lighting a single pixel also behaved as expected.

**Wiring, per pixel:** phototransistor collector to 5 V, emitter to its analog pin
(A0 to A5), and 10 kΩ from the emitter to ground.

## Analog version

1. The phototransistor and a 10 kΩ resistor turn light into a voltage, $V$.
2. A buffer passes $V$ through 20 kΩ to a mesh node, $H$.
3. 10 kΩ resistors join neighboring mesh nodes, so $H$ is a local average. This plays
   the role of the retina's horizontal cells.
4. A subtractor outputs $V_{out} = V_{ref} + (V - H)$, with $V_{ref} = 2.5$ V.

For the same edge, the ideal circuit gives:

| Pixel | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Output (V) | 2.73 | 2.85 | 3.14 | 1.86 | 2.15 | 2.27 |

With even light, every output is 2.50 V. The full circuit is in
[`docs/analog-circuit.png`](docs/analog-circuit.png). Unlike the digital version, the response fades
gradually, because the mesh spreads across the whole row.

## PCB

![3D view of both sides of the 4 × 4 board. The front has sixteen light sensors in a square grid, and the back has sixteen op-amp chips surrounded by resistors.](docs/pcb-3d.png)

*KiCad 3D view of the front (left) and back (right). The light sensors are simplified
stand-in models.*

The board extends the analog circuit to a 4 × 4 grid, so each pixel connects to its
neighbors above, below, left, and right.

- **Size:** 2 layers, 86 × 98 mm, with sensors 18 mm apart
- **Layout:** sensors on the front, op-amps and resistors on the back so they don't shade
  the sensors
- **Per pixel:** one MCP6004 quad op-amp and test points for $V$, $H$, and the output
- **Supply:** 3.3 V only, so $V_{ref}$ is 1.65 V. There is no reverse-polarity protection.

With the left half bright, every row should read:

| Column | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Output (V) | 2.10 | 2.32 | 0.98 | 1.20 |

These values come from the ideal circuit, not a measurement. The KiCad project, Gerbers,
parts list, and soldering map are in [`pcb/`](pcb).

### Copper layout

![Copper layout of the 4 × 4 board, front and back.](docs/pcb.png)

*Front (red) and back (blue).*

## Run it

- **Digital:** open `arduino/six_pixel_retina/six_pixel_retina.ino` in the Arduino IDE, or
  paste it into Tinkercad Circuits, and open the Serial Monitor at 9600 baud.
- **Analog:** open `ltspice/analog-retina-6px.asc` with LTspice and press Run.
- **PCB:** open `pcb/analog-retina-4x4.kicad_pro` in KiCad 7 or later.
- **Check the numbers:** `pip install -r model/requirements.txt`, then
  `python3 model/mesh.py`.

## Limits

- The op-amps are ideal, so the simulation doesn't show clipping, offset, or noise.
- Current sources stand in for the light sensors: 200 µA for bright and 10 µA for dark.
- Real resistors won't match perfectly, which will leave a small signal under even light.

## Next steps

1. Build the six-pixel row on a breadboard.
2. Check the sensor footprint against a real TEMT6000X01.
3. Order the PCB, then build and test one pixel before the rest.

## Background

The resistor mesh follows an idea from M. A. Mahowald and C. Mead, "The Silicon Retina,"
*Scientific American* 264(5), 76–82 (1991).
[doi:10.1038/scientificamerican0591-76](https://doi.org/10.1038/scientificamerican0591-76)

## License

[MIT](LICENSE), except the light sensor footprint in `pcb/analog-retina.pretty`, which comes
from the Digi-Key KiCad library and keeps
[its own license](pcb/analog-retina.pretty/LICENSE.md).
