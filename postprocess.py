import numpy as np
import matplotlib.pyplot as plt

def plot_results(mesh, flow):
    x = np.linspace(0, mesh.lx, mesh.nx)
    y = np.linspace(0, mesh.ly, mesh.ny)
    X, Y = np.meshgrid(x, y)

    # Velocity magnitude
    velocity_mag = np.sqrt(flow.u**2 + flow.v**2)

    plt.figure(figsize=(6, 5))
    plt.contourf(X, Y, velocity_mag, 20)
    plt.colorbar(label="Velocity Magnitude")
    plt.streamplot(X, Y, flow.u, flow.v, density=1.5)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Velocity Contours with Streamlines")
    plt.tight_layout()
    plt.savefig("velocity_streamlines.png")
    plt.show()


    # ---- Velocity contour ----
    plt.figure()
    plt.contourf(X, Y, velocity_mag, 30)
    plt.colorbar(label="Velocity Magnitude")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Velocity Magnitude Contour")
    plt.savefig("velocity_contour.png")
    plt.close()

    # ---- Pressure contour ----
    plt.figure()
    plt.contourf(X, Y, flow.p, 30)
    plt.colorbar(label="Pressure")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Pressure Contour")
    plt.savefig("pressure_contour.png")
    plt.close()

    # ---- Streamlines ----
    plt.figure()
    plt.streamplot(X, Y, flow.u, flow.v, density=1.2)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Streamlines")
    plt.savefig("streamlines.png")
    plt.close()
