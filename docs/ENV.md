# Environment & Tooling Specification

This document records the exact tool versions and environment configuration used for developing the Active-Fin-Controlled Model Rocket project.

## Tool Versions (Phase 0)

| Tool | Version / Path | Purpose |
|---|---|---|
| **OS** | Windows 11 Home 10.0.26300 | Development host |
| **Python** | 3.14.3 | CAD (CadQuery), simulation, scripts |
| **KiCad** | 10.0.9 (`/c/Program Files/KiCad/10.0/bin/kicad-cli.exe`) | Schematic capture & PCB layout |
| **PlatformIO** | 6.2.0 (`pio`) | Firmware compilation & native unit testing |
| **Blender** | 5.3 (`/c/Program Files/Blender Foundation/Blender 5.3/blender.exe`) | 3D visualization & rendering |
| **Git / GitHub CLI** | Git 2.50.1, GH 2.108.0 | Version control & PR management |
| **Trimesh / Pygltflib** | Trimesh 5.2.5, Pygltflib 1.16.5 | CAD export & mesh processing |
| **CadQuery** | 2.8.0 (OCP 7.9.3.1.1) | Parametric mechanical CAD |

## Environment Setup Instructions
1. Install Python 3.10+ and add to PATH.
2. Install KiCad 10+.
3. Install Blender 5.3+.
4. Install PlatformIO CLI (`pip install platformio`).
5. Install Python dependencies: `pip install -r requirements.txt`.
