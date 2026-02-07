from mesh import StructuredMesh2D
from solver import FlowField
from boundary import apply_lid_driven_bc

# Create mesh
mesh = StructuredMesh2D(nx=50, ny=50)

# Physical parameters
Re = 100          # Reynolds number
U_lid = 1.0       # Lid velocity
L = 1.0           # Cavity length

nu = U_lid * L / Re


# Initialize flow field
flow = FlowField(mesh, nu=nu, dt=0.001)

# Apply initial boundary conditions
apply_lid_driven_bc(flow)
# Time step chosen to satisfy CFL condition for stability

# Time-stepping loop
for step in range(100):
    flow.momentum_predictor()
    flow.pressure_poisson(iterations=50)
    flow.velocity_correction()
    apply_lid_driven_bc(flow)

    if step % 10 == 0:
        print(f"Step {step} completed")

print("Simulation completed successfully.")

from postprocess import plot_results

plot_results(mesh, flow)
print("Post-processing completed. Images saved.")

