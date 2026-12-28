# Design Decision Record

| ID | Decision | Alternatives considered | Rationale | Evidence |
|---|---|---|---|---|
| DDR-001 | PLECS Standalone v5.0.10 (64-bit), Octave init scripts, one parameter file | Hard-coded values in dialogs | Reproducible; no value typed twice | plecs/dab_params.m |
| DDR-002 | Model one 10 kW SST cell, 800 V -> 400 V | Full multi-cell SST | One cell captures the DAB physics; cells are identical | - |
| DDR-003 | Turns ratio n = 2 | n = 1.8, 2.2 | Gives d = V1/(n*V2) = 1 at nominal -> widest ZVS range | Eq. ZVS conditions |
| DDR-004 | fs = 50 kHz | 20 kHz, 100 kHz | SiC-friendly balance of magnetics size vs switching loss | - |
| DDR-005 | Lk = 100 uH (primary-referred) | 80 uH, 120 uH | phi = 34.9 deg at 10 kW, 1.6x power headroom, ZVS to ~31 % load at 440 V | L trade-off table |
| DDR-006 | Single-Phase-Shift (SPS) modulation | EPS, DPS, TPS | Simplest baseline; known limit: ZVS loss + circulating current when d != 1 | Future work |
| DDR-007 | V2 operating envelope 360-440 V | Fixed 400 V | Tests robustness and ZVS boundaries | - |
| DDR-008 | Sign convention: P > 0 means V1 -> V2; i_L > 0 flows node a -> Lk -> T1 | - | Fixes the meaning of every plotted sign | Am_dc1, Am_iL orientation |