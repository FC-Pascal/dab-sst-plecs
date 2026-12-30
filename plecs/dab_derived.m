% dab_derived.m -- derived quantities + self-check. Run after dab_params.m
% 1. Basics
Ts_sw = 1/fs;                 % switching period [s]
w_sw  = 2*pi*fs;              % angular switching frequency [rad/s]
d     = V1/(n_tr*V2);         % voltage conversion ratio [-]

% 2. Maximum transferable power (phi = 90 deg)
P_max = n_tr*V1*V2/(8*fs*Lk);
assert(P_rated <= P_max, 'P_rated = %.0f W exceeds P_max = %.0f W: reduce P_rated or Lk', P_rated, P_max);

% 3. Phase shift for rated power: D^2 - D + P/k = 0, D = phi/pi
k_P       = n_tr*V1*V2/(2*fs*Lk);
D_rated   = (1 - sqrt(1 - 4*P_rated/k_P))/2;
phi_rated = pi*D_rated;       % [rad]

% 4. Inductor current at switching instants (primary-referred)
wL    = w_sw*Lk;
i_0   = -(V1*pi - n_tr*V2*(pi - 2*phi_rated))/(2*wL);  % primary edge
i_phi =  (n_tr*V2*pi - V1*(pi - 2*phi_rated))/(2*wL);  % secondary edge

% 5. RMS current (two linear segments per half-period)
ms     = D_rated*(i_0^2 + i_0*i_phi + i_phi^2)/3 ...
       + (1-D_rated)*(i_phi^2 - i_phi*i_0 + i_0^2)/3;
i_rms  = sqrt(ms);            % primary RMS [A]
i_rms2 = n_tr*i_rms;          % secondary RMS [A]

% 6. Self-check: power from the current waveform must equal P_rated
i_avg   = D_rated*(i_0 + i_phi)/2 + (1-D_rated)*(i_phi - i_0)/2;
P_check = V1*i_avg;
assert(abs(P_check - P_rated)/P_rated < 1e-3, 'Power check FAILED');
% 7. Gate timing: secondary bridge is delayed by phi/360 of a period
t_shift = mod(phi_op_deg/360, 1)*Ts_sw;   % [s]; mod() turns a negative phi into a lead
% 8. Analytical operating point at the commanded phase shift (either direction, any d)
phi_op = phi_op_deg*pi/180;                                   % [rad]
i_init = -(V1*pi - n_tr*V2*(pi - 2*abs(phi_op)))/(2*wL);      % i_L at t = 0 (steady state)
if phi_op >= 0                       % forward: steep segment first
  s1 = V1 + n_tr*V2;  t1 = abs(phi_op);
else                                 % reverse: shallow segment first
  s1 = V1 - n_tr*V2;  t1 = pi - abs(phi_op);
end
t2       = pi - t1;                                           % duration of segment 2 [rad]
i_mid    = i_init + s1*t1/wL;                                 % i_L at the end of segment 1
i_end    = -i_init;                                           % half-wave symmetry
i_rms_op = sqrt((t1*(i_init^2 + i_init*i_mid + i_mid^2) + ...
                 t2*(i_mid^2 + i_mid*i_end + i_end^2))/(3*pi));
P_op     = n_tr*V1*V2*phi_op*(pi - abs(phi_op))/(2*pi^2*fs*Lk);

if ~exist('quiet','var') || ~quiet
  fprintf('--- DAB derived parameters ---\n');
  fprintf('Ts_sw = %.2f us | d = %.3f | P_max = %.2f kW\n', Ts_sw*1e6, d, P_max/1e3);
  fprintf('phi_rated = %.2f deg\n', phi_rated*180/pi);
  fprintf('i_0 = %.2f A | i_phi = %.2f A | i_rms = %.2f A | i_rms2 = %.2f A\n', i_0, i_phi, i_rms, i_rms2);
  fprintf('P_check = %.1f W  (self-check passed)\n', P_check);
end