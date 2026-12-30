"""Fig. M2-07: simulated vs analytical SPS power and RMS current over the phase-shift sweep.

Reads  results/processed/M2_phi_sweep.csv       (37 PLECS runs)
       results/processed/M2_phi_analytical.csv  (dense analytical curve from dab_derived.m)
Writes reports/figures/M2/fig_M2_07_phi_sweep_verification.png and .pdf
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

REPO = Path(__file__).resolve().parents[1]
DATA = REPO / "results" / "processed"
OUT = REPO / "report" / "figures" / "M2"
OUT.mkdir(parents=True, exist_ok=True)

sim = np.genfromtxt(DATA / "M2_phi_sweep.csv", delimiter=",", names=True)
ana = np.genfromtxt(DATA / "M2_phi_analytical.csv", delimiter=",", names=True)

PHI_RATED = 34.89                        # rated operating point [deg] (DDR-005)
P_MAX_KW = ana["P_an_W"].max() / 1e3     # read from the data, not retyped
err_P = np.nanmax(np.abs(sim["errP_pctPmax"]))
err_I = np.nanmax(np.abs(sim["errI_pct"]))

plt.rcParams.update({"font.size": 10, "font.family": "serif", "mathtext.fontset": "dejavuserif"})
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 6.0), sharex=True)

# Top: transferred power
ax1.plot(ana["phi_deg"], ana["P_an_W"] / 1e3, color="0.15", lw=1.4, label="Analytical (SPS model)")
ax1.plot(sim["phi_deg"], sim["P_sim_W"] / 1e3, "o", ms=5, mfc="none", mec="tab:blue", mew=1.2,
         label="PLECS simulation")
for s in (-1, 1):
    ax1.axhline(s * P_MAX_KW, color="0.5", ls=":", lw=0.9)
    ax1.axvline(s * PHI_RATED, color="tab:red", ls="--", lw=0.9)
ax1.annotate(r"$\pm P_{max}$ = %.1f kW" % P_MAX_KW, xy=(-88, P_MAX_KW), xytext=(0, -12),
             textcoords="offset points", fontsize=9, color="0.35")
ax1.annotate(r"rated, $\varphi$ = $\pm$%.1f°" % PHI_RATED, xy=(-PHI_RATED, 0.55 * P_MAX_KW), xytext=(4, 0),
             textcoords="offset points", fontsize=9, color="tab:red")
ax1.axhline(0, color="0.3", lw=0.6)
ax1.set_ylabel("Transferred power $P$ (kW)")
ax1.legend(loc="lower right", frameon=False)
ax1.set_ylim(-1.15 * P_MAX_KW, 1.15 * P_MAX_KW)
ax1.grid(alpha=0.3)

# Bottom: primary RMS current
ax2.plot(ana["phi_deg"], ana["Irms_an_A"], color="0.15", lw=1.4, label="Analytical")
ax2.plot(sim["phi_deg"], sim["Irms_sim_A"], "s", ms=4.5, mfc="none", mec="tab:orange", mew=1.2,
         label="PLECS simulation")
for s in (-1, 1):
    ax2.axvline(s * PHI_RATED, color="tab:red", ls="--", lw=0.9)
ax2.set_ylabel(r"Primary RMS current $I_{L,\mathrm{rms}}$ (A)")
ax2.set_xlabel(r"Phase shift $\varphi$ (deg)  —  $\varphi > 0$: power $V_1 \rightarrow V_2$")
ax2.set_xlim(-92, 92)
ax2.set_xticks(np.arange(-90, 91, 30))
ax2.legend(loc="upper center", frameon=False)
ax2.grid(alpha=0.3)
ax2.text(0.99, 0.04, "max |ΔP| = %.4f %% of $P_{max}$\nmax |Δ$I_{rms}$| = %.3f %%" % (err_P, err_I),
         transform=ax2.transAxes, ha="right", va="bottom", fontsize=8.5,
         bbox=dict(boxstyle="round", fc="white", ec="0.7"))

fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(OUT / f"fig_M2_07_phi_sweep_verification.{ext}", dpi=300)
print("Saved:", OUT / "fig_M2_07_phi_sweep_verification.png")
print(f"max |errP| = {err_P:.5f} % of Pmax | max |errI| = {err_I:.4f} %")