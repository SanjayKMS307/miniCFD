def apply_lid_driven_bc(flow):
    u, v = flow.u, flow.v

    # Velocity BCs
    u[0, :] = 0.0
    u[:, 0] = 0.0
    u[:, -1] = 0.0
    u[-1, :] = 1.0  # moving lid

    v[0, :] = 0.0
    v[-1, :] = 0.0
    v[:, 0] = 0.0
    v[:, -1] = 0.0
