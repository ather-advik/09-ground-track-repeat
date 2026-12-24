from __future__ import annotations

def solve(orbit_period_s, rotation_period_s, tolerance=1e-9):
    if min(orbit_period_s,rotation_period_s,tolerance)<=0: raise ValueError("inputs must be positive")
    ratio=rotation_period_s/orbit_period_s
    best=min(((abs(p/q-ratio),p,q) for q in range(1,1001) for p in [round(ratio*q)]), key=lambda x:x[0])
    return {"orbits":best[1],"rotations":best[2],"error":best[0]}
