"""Ideal model of the six-pixel analog retina.

Each pixel voltage V feeds a mesh node H through RV. Neighboring mesh nodes
join through RH. The output is VREF + (V - H).

Run: python3 model/mesh.py
"""
import numpy as np

RV = 20e3       # pixel to mesh, ohms
RH = 10e3       # mesh node to neighbor, ohms
R_LOAD = 10e3   # photocurrent to voltage, ohms
VREF = 2.5      # volts
BRIGHT, DARK = 200e-6, 10e-6  # photocurrent, amps


def outputs(light, rv=RV, rh=RH):
    """Output voltages for a row of pixels; light is 1 (bright) or 0 (dark)."""
    v = np.where(np.asarray(light) == 1, BRIGHT, DARK) * R_LOAD
    n = len(v)
    # Kirchhoff's current law at each mesh node: A @ h = v / rv
    a = np.eye(n) / rv
    for i in range(n - 1):
        a[i, i] += 1 / rh
        a[i + 1, i + 1] += 1 / rh
        a[i, i + 1] -= 1 / rh
        a[i + 1, i] -= 1 / rh
    h = np.linalg.solve(a, v / rv)
    return VREF + v - h


if __name__ == "__main__":
    patterns = {
        "edge": [1, 1, 1, 0, 0, 0],
        "even": [1, 1, 1, 1, 1, 1],
        "spot": [0, 0, 1, 0, 0, 0],
    }
    for name, light in patterns.items():
        print(f"{name:5}", "  ".join(f"{x:.2f}" for x in outputs(light)), "V")
