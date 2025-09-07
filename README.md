# 3D Geometry Manipulation & Simulation
A lightweight Python project for **3D transformations, interpolation, and simple simulation** loops,
with a minimal example that spins a cube using Matplotlib. Designed as a clean, resume-ready,
GitHub-friendly reference project.

## Features
- **Transforms**: translation, rotation (Euler + quaternion), scaling, composition & inversion
- **Interpolation**: LERP for vectors and **SLERP** for quaternions
- **Meshes**: procedural cube + apply transform to vertices, compute AABB
- **Simulation**: fixed-timestep update loop for deterministic animation
- **Tests**: basic unit tests for transforms and interpolation

## Quick Start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python examples/spin_cube.py
```

## Structure
```
src/geom3d/*
examples/spin_cube.py
tests/test_transform.py
```
Thank You