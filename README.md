# 2D Lid-Driven Cavity Flow – Mini CFD Solver (Python)

This repository contains a **beginner-friendly 2D Computational Fluid Dynamics (CFD) solver**
for the classic **lid-driven cavity problem**, implemented entirely in **Python** using the
**Finite Difference Method (FDM)** and **pressure correction (projection) method**.

This project is intended for:
- Learning CFD fundamentals
- Understanding Navier–Stokes implementation
- Interview preparation
- Building a public CFD portfolio

---

## 🔹 Problem Description

A **square cavity** filled with an incompressible fluid:
- All walls are stationary **except the top wall**
- The **top lid moves left → right** with constant velocity
- Flow develops **vortices due to viscous effects**

This is a **benchmark CFD problem** used in academia and industry.

---

## 🔹 Governing Equations (Incompressible Flow)

### Continuity Equation
\[
\frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} = 0
\]

### Momentum Equations (2D Navier–Stokes)

**x-direction:**
\[
\frac{\partial u}{\partial t}
+ u\frac{\partial u}{\partial x}
+ v\frac{\partial u}{\partial y}
= -\frac{1}{\rho}\frac{\partial p}{\partial x}
+ \nu \left(
\frac{\partial^2 u}{\partial x^2}
+ \frac{\partial^2 u}{\partial y^2}
\right)
\]

**y-direction:**
\[
\frac{\partial v}{\partial t}
+ u\frac{\partial v}{\partial x}
+ v\frac{\partial v}{\partial y}
= -\frac{1}{\rho}\frac{\partial p}{\partial y}
+ \nu \left(
\frac{\partial^2 v}{\partial x^2}
+ \frac{\partial^2 v}{\partial y^2}
\right)
\]

---

## 🔹 Numerical Method

- **Grid**: Structured Cartesian grid
- **Discretization**: Finite Difference Method (FDM)
- **Time marching**: Explicit (Transient)
- **Pressure–velocity coupling**: Projection method
- **Poisson solver**: Iterative pressure correction

---

## 🔹 Boundary Conditions (Lid-Driven Cavity)

| Wall | u | v |
|----|----|----|
| Top wall (lid) | U = 1.0 | 0 |
| Bottom wall | 0 | 0 |
| Left wall | 0 | 0 |
| Right wall | 0 | 0 |

---

## 🔹 Reynolds Number

\[
Re = \frac{U L}{\nu}
\]

For this simulation:
- **Re = 100**
- **L = 1**
- **U = 1**
- **ν = 0.01**

---

## 🔹 Project Structure

```text
miniCFD/
│
├── main.py          # Simulation driver
├── mesh.py          # Grid generation
├── solver.py        # Momentum & pressure solvers
├── boundary.py      # Boundary conditions
├── postprocess.py   # Contours & streamlines
│
├── velocity_contour.png
├── pressure_contour.png
├── velocity_streamlines.png
└── README.md
