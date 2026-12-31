#!/usr/bin/env python3
"""Soak statistics of IFrun066 for the Ni4N5_069 row of SI Table S4.

PR 21, S. Baird's request of 2026-12-31 (third), item 5: Table S4 said the
log of Ni4N5_069 (the specimen of main-text Fig. 4b) was missing. It is
IFrun066 (Ni4N5_068,069_1300C_12h), whose log is in the laboratory's Box
data_log folder and in the raw-data deposit, not on main. This applies the
definitions of soak_stats.py (same directory) to that one log.

Usage (log fetched with ../ebsd_quality/scripts/box_fetch.py):
    python3 ifrun066_soak.py "/tmp/box/data_log/IFrun061-080/IFrun066_Ni4N5_068,069_1300C_12h.xlsx"

Result (2026-12-31; log SHA-256 ccffe8f1ac4b256e..., 263,977 bytes):
    no band and band15: n = 8641, 1299.27 +/- 2.86 C, 12.0 h,
    command 2.052 mA, flow 20.03-20.09 SCCM indicated; band10: 1299.29 C.
    Peak reading of the run 1308.7 C.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("soak_stats", HERE / "soak_stats.py")
ss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ss)

for arg in sys.argv[1:]:
    path = Path(arg)
    r = ss.run(path)
    print(path.name, "setpoint", r["setpoint_C"])
    for key in ("no_band", "band15", "band10"):
        st = r[key]
        print(f"  {key}: n={st['n']} T={st['T_mean']:.2f} +/- {st['T_sd']:.2f} C, "
              f"window {st['window_h']:.2f} h, command {st['P_mean_mA']:.3f} mA, "
              f"flow {st['flow_sccm_range']}")
