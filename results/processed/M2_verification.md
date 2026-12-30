| Quantity (phi_op = ±34.89 deg) | Analytical | Simulated | Error |
|---|---|---|---|
| P, forward | +10 000.77 W | +10 000.77 W | < 0.001 % |
| P, reverse | -10 000.77 W | -10 000.77 W | < 0.001 % |
| i_L at primary edge | -15.507 A | -15.505 A | 0.01 % |
| i_L flat top | +15.507 A | +15.508 A | 0.01 % |
| Ramp time (= phase shift) | 1.93833 us | 1.93833 us | < 0.01 % |
| Ramp slope (V1 + nV2)/Lk | 1.600e7 A/s | 31.0133 A / 1.93833 us = 1.600e7 A/s | < 0.01 % |

Sweep (37 runs, phi = -90..90 deg): max |dP| = 0.0000 % of Pmax. I_rms shows a constant +2–3 mA bias,
explained by trapezoidal integration of i^2 on linear ramps (error ∝ h^2·(di/dt)^2·t_ramp; predicted
3.3 mA at 90 deg, 2.7 mA at 5 deg, matching observation). This is post-processing error, not model error.