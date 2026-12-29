# Electronic retina

A six-pixel circuit that responds to light the way the retina's early layers do:
each pixel reports how it differs from its surroundings. Edges show up, and evenly
lit areas go quiet. This is called a **center-surround** response.

**Status:** simulation only. No hardware has been built yet.

| Version | How it works | Tested in | Result |
|---|---|---|---|
| Digital | An Arduino Uno reads six phototransistors and subtracts each pixel's neighbors in code | Tinkercad | Passed all four light patterns |
| Analog | Op-amps and a resistor mesh do the same job with no code | LTspice | Edge and even-light patterns work |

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

## Run it

- **Digital:** open `arduino/six_pixel_retina/six_pixel_retina.ino` in the Arduino IDE, or
  paste it into Tinkercad Circuits, and open the Serial Monitor at 9600 baud.
- **Analog:** open `ltspice/analog-retina-6px.asc` with LTspice and press Run.
- **Check the numbers:** `pip install -r model/requirements.txt`, then
  `python3 model/mesh.py`.

## Limits

- The op-amps are ideal, so the simulation doesn't show clipping, offset, or noise.
- Current sources stand in for the light sensors: 200 µA for bright and 10 µA for dark.
- Real resistors won't match perfectly, which will leave a small signal under even light.

## Next steps

1. Build the six-pixel row on a breadboard.
2. Simulate a 4 × 4 grid.
3. Design a PCB with a square layout.

## Background

The resistor mesh follows an idea from M. A. Mahowald and C. Mead, "The Silicon Retina,"
*Scientific American* 264(5), 76–82 (1991).
[doi:10.1038/scientificamerican0591-76](https://doi.org/10.1038/scientificamerican0591-76)

## License

[MIT](LICENSE)
