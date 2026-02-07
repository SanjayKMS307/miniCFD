import numpy as np

class FlowField:
    def __init__(self, mesh, rho=1.0, nu=0.01, dt=0.001):
        self.mesh = mesh
        self.rho = rho
        self.nu = nu
        self.dt = dt

        nx, ny = mesh.nx, mesh.ny

        # Velocity and pressure fields
        self.u = np.zeros((ny, nx))
        self.v = np.zeros((ny, nx))
        self.p = np.zeros((ny, nx))

        # Intermediate velocities (predictor step)
        self.u_star = np.zeros_like(self.u)
        self.v_star = np.zeros_like(self.v)

    def momentum_predictor(self):
        u, v = self.u, self.v
        u_star, v_star = self.u_star, self.v_star

        dx, dy = self.mesh.dx, self.mesh.dy
        dt, nu = self.dt, self.nu

        for j in range(1, self.mesh.ny - 1):
            for i in range(1, self.mesh.nx - 1):

                # x-momentum
                du_dx = (u[j, i] - u[j, i-1]) / dx
                du_dy = (u[j, i] - u[j-1, i]) / dy

                d2u_dx2 = (u[j, i+1] - 2*u[j, i] + u[j, i-1]) / dx**2
                d2u_dy2 = (u[j+1, i] - 2*u[j, i] + u[j-1, i]) / dy**2

                convection_u = u[j, i]*du_dx + v[j, i]*du_dy
                diffusion_u = nu * (d2u_dx2 + d2u_dy2)

                u_star[j, i] = u[j, i] + dt * (-convection_u + diffusion_u)

                # y-momentum
                dv_dx = (v[j, i] - v[j, i-1]) / dx
                dv_dy = (v[j, i] - v[j-1, i]) / dy

                d2v_dx2 = (v[j, i+1] - 2*v[j, i] + v[j, i-1]) / dx**2
                d2v_dy2 = (v[j+1, i] - 2*v[j, i] + v[j-1, i]) / dy**2

                convection_v = u[j, i]*dv_dx + v[j, i]*dv_dy
                diffusion_v = nu * (d2v_dx2 + d2v_dy2)

                v_star[j, i] = v[j, i] + dt * (-convection_v + diffusion_v)

    def pressure_poisson(self, iterations=50):
        nx, ny = self.mesh.nx, self.mesh.ny
        dx, dy = self.mesh.dx, self.mesh.dy

        for _ in range(iterations):
            p_old = self.p.copy()

            for j in range(1, ny-1):
                for i in range(1, nx-1):
                    rhs = (self.rho / self.dt) * (
                        (self.u_star[j, i+1] - self.u_star[j, i-1]) / (2*dx) +
                        (self.v_star[j+1, i] - self.v_star[j-1, i]) / (2*dy)
                    )

                    self.p[j, i] = (
                        (p_old[j, i+1] + p_old[j, i-1]) * dy**2 +
                        (p_old[j+1, i] + p_old[j-1, i]) * dx**2 -
                        rhs * dx**2 * dy**2
                    ) / (2 * (dx**2 + dy**2))

            # Pressure boundary conditions
            self.p[:, 0]  = self.p[:, 1]
            self.p[:, -1] = self.p[:, -2]
            self.p[0, :]  = self.p[1, :]
            self.p[-1, :] = 0.0   # reference pressure

    def velocity_correction(self):
        dx, dy = self.mesh.dx, self.mesh.dy

        for j in range(1, self.mesh.ny-1):
            for i in range(1, self.mesh.nx-1):
                self.u[j, i] = self.u_star[j, i] - \
                    (self.dt / self.rho) * \
                    (self.p[j, i+1] - self.p[j, i-1]) / (2*dx)

                self.v[j, i] = self.v_star[j, i] - \
                    (self.dt / self.rho) * \
                    (self.p[j+1, i] - self.p[j-1, i]) / (2*dy)
