import os
import numpy as np
from pathlib import Path

# ---------- Project directories ----------
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]

RAW_DIR = REPO_ROOT / "data" / "raw" / "300K_2.0kms_Z"
OUT_DIR = REPO_ROOT / "data" / "processed" / "300K_2.0kms_Z"

# ---------- Input profile files ----------
PRESS_FILE = RAW_DIR / "press_sv_300K_2p0_Z.profile"
DENZ_FILE  = RAW_DIR / "denz_300K_2p0_Z.profile"
TEMP_FILE  = RAW_DIR / "temp_300K_2p0_Z.profile"
VELZ_FILE  = RAW_DIR / "velocityZ_300K_2p0_Z.profile"

# Equilibrated box dimensions from your 300K log (step 10000 of NPT)
Lx = 43.573879
Ly = 43.573879
Lz_eq = 435.73879
N_CHUNKS = 50
DT_PS = 0.001

V_CHUNK_EQ = Lx * Ly * (0.02 * Lz_eq)
SV_TO_GPA = 1.0e-4 / V_CHUNK_EQ  # neg_trace_sv is already divided by 3 in your LAMMPS script


def read_lammps_profile(path, n_chunks):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Could not find: {path}")

    steps, coords, ncounts, values = [], None, [], []
    with open(path, "r") as f:
        while True:
            line = f.readline()
            if not line:
                break
            parts = line.strip().split()
            if not parts or parts[0].startswith("#"):
                continue
            if len(parts) == 3 and parts[1].isdigit() and int(parts[1]) == n_chunks:
                ts = int(parts[0])
                c_arr = np.empty(n_chunks)
                n_arr = np.empty(n_chunks)
                v_arr = np.empty(n_chunks)
                ok = True
                for i in range(n_chunks):
                    row_line = f.readline()
                    if not row_line:
                        ok = False
                        break
                    row = row_line.split()
                    c_arr[i] = float(row[1])
                    n_arr[i] = float(row[2])
                    v_arr[i] = float(row[3])
                if ok:
                    steps.append(ts)
                    if coords is None:
                        coords = c_arr
                    ncounts.append(n_arr)
                    values.append(v_arr)

    return np.array(steps), coords, np.array(ncounts), np.array(values)


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)

    steps, coords, ncount, sv_raw = read_lammps_profile(PRESS_FILE, N_CHUNKS)
    _, _, _, density_gcm3 = read_lammps_profile(DENZ_FILE, N_CHUNKS)
    _, _, _, temp_K = read_lammps_profile(TEMP_FILE, N_CHUNKS)
    _, _, _, vz_Aps = read_lammps_profile(VELZ_FILE, N_CHUNKS)

    time_ps = steps * DT_PS
    pressure_gpa = sv_raw * SV_TO_GPA
    vz_kms = vz_Aps * 0.1

    np.savez_compressed(
        os.path.join(OUT_DIR, "data_300K_2p0_Z.npz"),
        steps=steps,
        time_ps=time_ps,
        coords=coords,
        ncount=ncount,
        pressure_gpa=pressure_gpa,
        density_gcm3=density_gcm3,
        temp_K=temp_K,
        vz_kms=vz_kms,
    )

    header = "Step,Time_ps," + ",".join([f"Bin_{i+1}" for i in range(N_CHUNKS)])
    for fname, arr in [
        ("pressure_GPa.csv", pressure_gpa),
        ("density_gcm3.csv", density_gcm3),
        ("temp_K.csv", temp_K),
        ("velZ_kms.csv", vz_kms),
    ]:
        np.savetxt(
            os.path.join(OUT_DIR, fname),
            np.column_stack([steps, time_ps, arr]),
            delimiter=",",
            header=header,
            comments="",
            fmt="%.6f",
        )

    print("Done.")
    print("Timesteps parsed:", len(steps), f"({time_ps[0]} ps to {time_ps[-1]} ps)")
    print("Saved CSVs and .npz in:", OUT_DIR)