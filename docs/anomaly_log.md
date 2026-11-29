# Anomaly Log
## ANOM-001: Infeasible power request passes self-check
- Symptom: With P_rated = 20 kW, script reported phi = 90 deg, P_check = 20 kW, "passed".
- Expected value (from equations): Request is infeasible; P_max = 16 kW for Lk = 100 uH.
- Observed value: Real parts of complex results printed as valid numbers.
- Hypothesis: Negative discriminant gives complex D; fprintf drops the imaginary part.
- Test performed: Computed D = 0.5 - 0.25i by hand; D(1-D) = 0.3125 = P/k exactly.
- Root cause: Self-check verified algebraic consistency, not physical feasibility.
- Fix: Feasibility guard assert(P_rated <= P_max) after computing P_max and before solving for D and phi.
- Evidence (figure ID): Console logs before/after fix (text, Appendix).