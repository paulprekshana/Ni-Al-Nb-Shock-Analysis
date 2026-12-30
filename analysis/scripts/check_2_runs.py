
import csv
import os
import numpy as np
import matplotlib.pyplot as plt

CHECKS = [
    (
        "300K_2.0",
        r"C:\Users\mousu\OneDrive\Prekshana_research_shock\Prekshana_codes_Z\Zdirection_codes\300k_2kms_z\shock_hugonoit_analysis\data_300k_2k",
        4.5,
        435.73879,
        "data_300K_2p0_Z.npz"
    ),
    (
        "900K_1.3",
        r"C:\Users\mousu\OneDrive\Prekshana_research_shock\Prekshana_codes_Z\Zdirection_codes\900k_1.3kms_z\shock_hugonoit_analysis_900k\results_900K_1p3_Z",
        5.5,
        438.00343,
        "data_900K_1p3_Z.npz"
    ),
]


def load_csv(path):
    with open(path, "r", newline="") as f:
        r = csv.reader(f)
        h = next(r)

        ti = h.index("Time_ps")
        bi = [i for i, c in enumerate(h) if c.startswith("Bin_")]

        t, rows = [], []

        for row in r:
            if row:
                t.append(float(row[ti]))
                rows.append([float(row[i]) for i in bi])

    return np.array(t), np.array(rows)


fig, axes = plt.subplots(2, 2, figsize=(11, 7.5))


for col_idx, (name, rdir, tmax, Lz_eq, npz_name) in enumerate(CHECKS):

    # Load processed NPZ data to obtain normalized spatial coordinates
    npz_path = os.path.join(rdir, npz_name)
    data = np.load(npz_path)

    coords = data["coords"]
    z_nm = coords * Lz_eq * 0.1

    # Load velocity and pressure CSV files
    t, vz = load_csv(os.path.join(rdir, "velZ_kms.csv"))
    t_pressure, p = load_csv(os.path.join(rdir, "pressure_GPa.csv"))

    # Verify that pressure and velocity time arrays match
    if not np.array_equal(t, t_pressure):
        raise ValueError(f"Time arrays do not match for {name}")

    # Verify spatial dimensions
    if vz.shape[1] != len(coords) or p.shape[1] != len(coords):
        raise ValueError(f"Spatial dimensions do not match for {name}")

    # Select snapshots within the specified time window
    valid = np.where((t >= 1.0) & (t <= tmax))[0]

    if len(valid) == 0:
        raise ValueError(f"No valid snapshots found for {name}")

    snaps = np.linspace(valid[0], valid[-1], 5, dtype=int)

    # Plot velocity and pressure profiles
    for idx in snaps:
        lbl = f"{t[idx]:.1f} ps"

        axes[0, col_idx].plot(z_nm, vz[idx], label=lbl)
        axes[1, col_idx].plot(z_nm, p[idx], label=lbl)

    axes[0, col_idx].set_title(f"{name}: Velocity $u_z$")
    axes[1, col_idx].set_title(f"{name}: Pressure $P$")

    axes[1, col_idx].set_xlabel("Initial Z Position (nm)")
    axes[0, col_idx].legend(fontsize=8)


axes[0, 0].set_ylabel("Velocity $u_z$ (km/s)")
axes[1, 0].set_ylabel("Pressure $P$ (GPa)")

for ax in axes.flat:
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
