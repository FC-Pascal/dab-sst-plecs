# Anomaly Log
## ANOM-001: Requested power above P_max (20 kW vs. 16 kW)
- Symptom: Phase-shift calculation hits the 90 deg ceiling and reports 20000.0 W even though requested power exceeds maximum transfer capability.
- Expected value (from equations): Real phase shift angle below 90 deg and transferable power capped at P_max = 16.00 kW (since P_rated = 20 kW > P_max).
- Observed value: phi_rated = 90.00 deg, i_0 = -40.00 A, i_phi = 40.00 A, i_rms = 34.94 A, i_rms2 = 69.87 A, and P_check = 20000.0 W in the Octave Console.
- Hypothesis: Setting P_rated above P_max makes 1 - 4*P_rated/k negative (-1.5), producing a complex square root in D_rated = (1 - sqrt(1 - 4*P_rated/k))/2.
- Test performed: Edited P_rated = 20e3; in plecs/dab_params.m (with V1 = 800 V, V2 = 400 V, fs = 50 kHz, n_tr = 2, Lk = 100 uH) and ran the M1 check script in PLECS Standalone.
- Root cause: The Single-Phase-Shift (SPS) quadratic formula has no real operating solution when requested power exceeds P_max = n_tr*V1*V2/(8*fs*Lk) = 16.00 kW.
- Fix: Treat P_rated > P_max as an invalid design point (and add a real-value / power-limit guard if needed), then restore P_rated = 10e3; in plecs/dab_params.m.
- Evidence (figure ID): None (Octave Console run with P_rated = 20e3; no exported figure yet).