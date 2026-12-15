function verify_control_beyond_me404()
%VERIFY_CONTROL_BEYOND_ME404  Symbolic and numerical verification of selected
%   identities and benchmarks in control-in-the-real-world_student.md and _instructor.md.

r = control_beyond_me404(false);

%% 1. Symbolic checks (MATLAB Symbolic Math Toolbox)
syms s z T k1 k2 l1 l2 q1 q2 qI rho_s real
assume(T > 0); assume(rho_s > 0);

A = sym([0, 1; 8, -2]);
B = sym([0; 1]);
C = sym([1, 0]);

assert(simplify(C * inv(s*eye(2) - A) * B - 1/(s^2 + 2*s - 8)) == 0, 'G(s) mismatch');
assert(simplify(det(s*eye(2) - (A - B*[k1, k2])) - (s^2 + (k2 + 2)*s + (k1 - 8))) == 0, 'CL char poly mismatch');
assert(simplify(det(s*eye(2) - (A - [l1; l2]*C)) - (s^2 + (l1 + 2)*s + (2*l1 + l2 - 8))) == 0, 'Obs char poly mismatch');

K_sym = sym([40, 6]);
L_sym = sym([28; 177]);
assert(simplify(-1 / (C * inv(A - B*K_sym) * B) - 32) == 0, 'Nbar mismatch');

Cobs_sym = simplify(K_sym * inv(s*eye(2) - (A - B*K_sym - L_sym*C)) * L_sym);
assert(simplify(Cobs_sym - (2182*s + 10664)/(s^2 + 36*s + 433)) == 0, 'C_obs(s) mismatch');

% Separation principle 4x4 check
Acl4_sym = [A - B*K_sym, B*K_sym; zeros(2), A - L_sym*C];
assert(simplify(det(s*eye(4) - Acl4_sym) - (s^2 + 8*s + 32)*(s + 15)^2) == 0, '4x4 char poly mismatch');

% Controllable-but-unobservable hidden mode counterexample
Aex = sym([2, 0; 0, -4]); Bex = sym([1; 1]); Cex = sym([0, 1]);
assert(simplify(Cex * inv(s*eye(2) - Aex) * Bex - 1/(s + 4)) == 0, 'Hidden-mode TF mismatch');

% ZOH matrix exponential formulas
Phi_sym = simplify(expm(A * T));
Phi_expected = (1/6) * [4*exp(2*T) + 2*exp(-4*T), exp(2*T) - exp(-4*T); ...
                        8*exp(2*T) - 8*exp(-4*T), 2*exp(2*T) + 4*exp(-4*T)];
assert(all(all(simplify(Phi_sym - Phi_expected) == 0)), 'Phi(T) mismatch');

Gamma_sym = simplify(int(expm(A * s) * B, s, 0, T));
Gamma_expected = (1/24) * [2*exp(2*T) + exp(-4*T) - 3; 4*exp(2*T) - 4*exp(-4*T)];
assert(all(all(simplify(Gamma_sym - Gamma_expected) == 0)), 'Gamma(T) mismatch');

% Tustin & Backward Euler on C_lead(s) = 160*(s + 5)/(s + 20) at Ts = 0.05 s
Clead_sym = 160*(s + 5)/(s + 20);
assert(simplify(subs(Clead_sym, s, 40*(z - 1)/(z + 1)) - (360*z - 280)/(3*z - 1)) == 0, 'Tustin mismatch');
assert(simplify(subs(Clead_sym, s, 20*(z - 1)/z) - (200*z - 160)/(2*z - 1)) == 0, 'Backward Euler mismatch');

% Stabilizing minimum-energy ARE check: Q/R -> 0 normalized by R = 1 -> P = [64 16; 16 4], K = [16 4]
P0 = sym([64, 16; 16, 4]);
assert(all(all(simplify(A.'*P0 + P0*A - P0*B*B.'*P0) == 0)), 'Minimum-energy ARE mismatch');
syms g_s real
assert(simplify(det(s*eye(2) - (A - g_s*B*[16, 4])) - (s^2 + (2 + 4*g_s)*s + 16*g_s - 8)) == 0, 'Gain-multiplier poly mismatch');

% Augmented LQR-PID (3,3) ARE check -> kI = sqrt(qI / rho_s)
syms pa11 pa12 pa13 pa22 pa23 pa33 real
Pa = [pa11, pa12, pa13; pa12, pa22, pa23; pa13, pa23, pa33];
Aa = sym([0, 1, 0; 8, -2, 0; -1, 0, 0]);
Ba = sym([0; 1; 0]);
AREa = simplify(Aa.'*Pa + Pa*Aa - Pa*Ba*(1/rho_s)*Ba.'*Pa + diag([q1, q2, qI]));
assert(simplify(AREa(3,3) - (qI - pa23^2/rho_s)) == 0, 'Augmented ARE (3,3) mismatch');

%% 2. Numerical checks
assert(r.part1.ctrbRank == 2 && abs(r.part1.ctrbDet + 1) < 1e-12);
assert(r.part1.obsvRank == 2 && abs(r.part1.obsvDet - 1) < 1e-12);
assert(r.part1.diVelObsvRank == 1);
assert(abs(r.part1.hiddenModeCtrbDet + 6) < 1e-12 && r.part1.hiddenModeObsvRank == 1);
assert(norm(r.part1.K - [40, 6]) < 1e-10);
assert(abs(r.part1.Nbar - 32) < 1e-10);
assert(norm(r.part1.L - [28; 177]) < 1e-10);
assert(abs(r.part1.obs_t005_true_thd - (-18.02)) < 0.05);
assert(abs(r.part1.obs_t005_est_thd - 41.85) < 0.05);
assert(abs(r.part1.obs_t030_diff_thd - 8.45) < 0.05);
assert(abs(r.part1.obs_angle_lock_t - 0.297) < 0.01);
assert(abs(r.part1.obs_rate_lock_t - 0.473) < 0.01);

% Discrete critical sampling period and stability at Ts = 0.02, 0.05, 0.15 vs 0.25
assert(abs(r.part2.Ts_crit - 0.23342) < 1e-4);
assert(all(r.part2.disc_max_r(1:3) < 1) && r.part2.disc_max_r(4) > 1);

% LQR guaranteed phase margin >= 60 deg and lower critical gain multiplier <= 0.5
assert(all(r.part3.PM >= 60.0 - 1e-6));
assert(all(r.part3.GM_lower <= 0.5 + 1e-4));
assert(abs(r.part3.ts_2pct(1) - 1.3728) < 0.005); % R = 0.01
assert(abs(r.part3.ts_2pct(4) - 2.2881) < 0.005); % R = 10
assert(abs(r.part3.pid_Ki - 20.0) < 1e-9);

% LQR + pole-placed observer margins
assert(abs(r.part3.lqr_obs_margins.PhaseMargin - 42.30) < 0.05);
assert(abs(r.part3.lqr_obs_margins.GainMargin(1) - 0.5253) < 0.001);
assert(abs(r.part3.lqr_obs_margins.GainMargin(2) - 7.6613) < 0.005);

% Nonlinear feedback linearization accuracy, peak torques, and local Routh stability
assert(abs(r.part4.lin_ss_rad - 1.8668) < 1e-4);
assert(abs(r.part4.lin_ss_deg - 106.96) < 0.05);
assert(abs(r.part4.fl_ss_deg - 120.0) < 0.01);
assert(abs(r.part4.fl_peak_deg - 120*(1 + exp(-pi))) < 0.05);
assert(abs(r.part4.fl_mis_ss_deg - 122.42) < 0.05);
assert(abs(r.part4.fl_pid_ss_deg - 120.0) < 0.05);
assert(abs(r.part4.fl_peak_u - 67.02) < 0.05);
assert(abs(r.part4.fl_pid_peak_u - 9.35) < 0.05);
assert(abs(r.part4.static_hold_u_mis - (-8.3138)) < 1e-3);
p = r.part4.mis_ipd_poly;
assert(all(p > 0) && p(2)*p(3) > p(4) && all(real(r.part4.mis_ipd_roots) < 0));

fprintf('ALL SYMBOLIC AND NUMERICAL CHECKS PASSED.\n');
end
