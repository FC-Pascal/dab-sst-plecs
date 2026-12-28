% dab_params.m -- base design values. SI units, angles in radians.
V1      = 800;      % primary DC link voltage [V]
V2      = 400;      % secondary DC bus voltage, nominal [V]
P_rated = 10e3;     % rated power [W]
fs      = 50e3;     % switching frequency [Hz]
n_tr    = 2;        % transformer turns ratio N1/N2 [-]
Lk      = 100e-6;   % series inductance, referred to primary [H]
%% Operating point (changed per experiment)
phi_op_deg = 34.89;   % commanded phase shift [deg]; positive = power flows V1 -> V2