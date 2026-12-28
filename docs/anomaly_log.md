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

## ANOM-002: Unbounded inductor current ramp (model wiring)
- Symptom: i_L staircases upward ~160 A per period (8 kA at 1 ms); P = -32 kW constant; n*v_s flat at +800 V.
- Expected value (from equations): i_L bounded, +/-15.51 A; P = +10 kW.
- Observed value: di/dt = 1.6e7 A/s in alternate half-cycles, zero in the others.
- Hypothesis: Lk sees a nonzero average voltage (volt-second imbalance).
- Test performed: 1600 V x 10 us / 100 uH = 160 A per period, matches the scope; P = 800 V x (-80/2) A = -32 kW, matches P_disp.
- Root cause: T1 secondary (and Vm_s) connected across the V2 DC rails instead of between leg midpoints c-d; the ideal transformer couples DC into the primary loop.
- Fix: Reconnected T1 secondary and Vm_s to nodes c and d.
- Evidence (figure ID): fig_M2_02a, fig_M2_02b.
- Real-world relevance: the same volt-second imbalance in hardware drives the transformer core into saturation.

## ANOM-003: Persistent DC offset in i_L
- Symptom: i_L swings 0 to +31 A instead of +/-15.5 A; P_disp correct (10 kW).
- Expected value (from equations): i_L(0) = i_0 = -15.51 A, zero mean.
- Observed value: +15.51 A DC offset, constant for the whole run.
- Hypothesis: Zero initial inductor current vs non-zero steady-state value; lossless loop (L/R = inf) cannot damp the difference.
- Test performed: Set Lk initial current = i_0 -> waveform centred at +/-15.51 A. (Optional: 0.1 ohm series R -> offset decays with tau = 1 ms.)
- Root cause: Start-up transient in an undamped circuit; DC offset x square-wave voltage = zero mean power, so power metrics hide it.
- Fix: Steady-state initial condition for open-loop studies. Hardware mitigation (soft-start / series DC blocking) deferred to control milestone.
- Evidence (figure ID): fig_M2_03, fig_M2_04 (fig_M2_05).
- Impact if uncorrected: i_rms 21.2 A vs 14.47 A (~2.15x conduction loss), primary ZVS lost, transformer DC bias.