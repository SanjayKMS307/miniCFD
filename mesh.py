import numpy as np

class StructuredMesh2D:
    def __init__(self, nx, ny, lx=1.0, ly=1.0):
        self.nx = nx
        self.ny = ny
        self.lx = lx
        self.ly = ly

        self.dx = lx / (nx - 1)
        self.dy = ly / (ny - 1)

        self.x = np.linspace(0, lx, nx)
        self.y = np.linspace(0, ly, ny)
        self.X, self.Y = np.meshgrid(self.x, self.y)

    def info(self):
        print("Structured 2D Mesh")
        print(f"Grid: {self.nx} x {self.ny}")
        print(f"dx = {self.dx:.4f}, dy = {self.dy:.4f}")
