function report = control_beyond_me404(makeFigures)
%CONTROL_BEYOND_ME404  Numerical calculations and figures for "Control in the Real World".
%   Unifying plant: 1-DOF inverted robotic arm (motorized pendulum, theta = 0 upright):
%       I * theta_dd + b * theta_d - m*g*l * sin(theta) = tau
%   Parameters: I = 1.0 kg*m^2, b = 2.0 N*m*s/rad, m*g*l = 8.0 N*m.
%
%   Usage:
%       report = control_beyond_me404();        % compute metrics and export figures
%       report = control_beyond_me404(false);   % compute metrics only

if nargin == 0
    makeFigures = true;
end

%% Unifying Plant Parameters & Linearized State-Space Model (about theta = 0)
I_arm = 1.0;
b_arm = 2.0;
mgl   = 8.0;

A = [0, 1; mgl/I_arm, -b_arm/I_arm];
B = [0; 1/I_arm];
C = [1, 0];
D = 0;
sys = ss(A, B, C, D);
G = tf(sys);

report.plant.A = A;
report.plant.B = B;
report.plant.C = C;
report.plant.D = D;
report.plant.olPoles = eig(A);

%% Part 1: Modern Control (State-Space, Pole Placement, Observer, Compensator)
report.part1.ctrbRank = rank(ctrb(A, B));
report.part1.ctrbDet  = det(ctrb(A, B));
report.part1.obsvRank = rank(obsv(A, C));
report.part1.obsvDet  = det(obsv(A, C));

% Unobservable contrast 1: frictionless double integrator with velocity sensor
Adi = [0, 1; 0, 0];
Cvel = [0, 1];
report.part1.diVelObsvRank = rank(obsv(Adi, Cvel));

% Unobservable contrast 2: controllable arm-pole mode hidden by sensor
Aunobs = diag([2, -4]);
Bunobs = [1; 1];
Cunobs = [0, 1];
report.part1.hiddenModeCtrbDet = det(ctrb(Aunobs, Bunobs));
report.part1.hiddenModeObsvRank = rank(obsv(Aunobs, Cunobs));

% Full-state feedback placing poles at -4 +/- 4j (wn = 4*sqrt(2), zeta = 1/sqrt(2))
pc = [-4 + 4i, -4 - 4i];
K = acker(A, B, pc);
Nbar = -1 / (C * ((A - B*K) \ B));

% Luenberger observer placing poles at -15, -15
po = [-15, -15];
L = acker(A', C', po)';

% Combined 4th-order system (Separation Principle)
Acl4 = [A - B*K, B*K; zeros(2), A - L*C];

% Observer-based compensator C_obs(s) = K * (sI - A + BK + LC)^-1 * L
Cobs = ss(A - B*K - L*C, L, K, 0);
Cobs_tf = tf(Cobs);
[z_obs, p_obs, k_obs] = zpkdata(Cobs_tf, 'v');
m_obs = allmargin(Cobs * G);

% Classical filtered-PD / lead compensator matching K = [40, 6] with filter pole at -20
% C_lead(s) = 40 + 6s/(1 + s/20) = 160*(s + 5)/(s + 20)
Clead = tf([160, 800], [1, 20]);
m_lead = allmargin(Clead * G);
T_lead = feedback(Clead * G, 1);

% Observer convergence metrics (theta(0) = 15 deg, xhat(0) = 0)
Acl_full_obs = [A, -B*K; L*C, A - B*K - L*C];
t_obs_fine = linspace(0, 1.5, 15001);
[~, ~, X_obs] = initial(ss(Acl_full_obs, zeros(4,1), eye(4), zeros(4,1)), [deg2rad(15); 0; 0; 0], t_obs_fine);
report.part1.obs_t005_true_thd = rad2deg(X_obs(501, 2));
report.part1.obs_t005_est_thd  = rad2deg(X_obs(501, 4));
report.part1.obs_t030_diff_thd = rad2deg(abs(X_obs(3001, 2) - X_obs(3001, 4)));
report.part1.obs_angle_lock_t  = t_obs_fine(find(rad2deg(abs(X_obs(:,1) - X_obs(:,3))) > 0.5, 1, 'last') + 1);
report.part1.obs_rate_lock_t   = t_obs_fine(find(rad2deg(abs(X_obs(:,2) - X_obs(:,4))) > 1.0, 1, 'last') + 1);

report.part1.K = K;
report.part1.Nbar = Nbar;
report.part1.L = L;
report.part1.clPoles = eig(A - B*K);
report.part1.obsPoles = eig(A - L*C);
report.part1.full4Poles = eig(Acl4);
report.part1.Cobs_z = z_obs;
report.part1.Cobs_p = p_obs;
report.part1.Cobs_k = k_obs;
report.part1.Cobs_margins = m_obs;
report.part1.Clead_margins = m_lead;
report.part1.Clead_poles = pole(T_lead);
report.part1.Clead_bw = bandwidth(T_lead);

%% Part 2: Discrete-Time Control (z-Transform, ZOH, Tustin, Unit Circle Stability)
Ts_nom = 0.05; % 20 Hz
sysd_nom = c2d(sys, Ts_nom, 'zoh');
Gd_nom = c2d(G, Ts_nom, 'zoh');
Cd_tustin_nom = c2d(Clead, Ts_nom, 'tustin');

% Critical sampling period where Tustin(Clead) + ZOH(G) exits unit circle
f_maxr = @(Ts) max(abs(pole(feedback(c2d(Clead, Ts, 'tustin') * c2d(G, Ts, 'zoh'), 1)))) - 1;
Ts_crit = fzero(f_maxr, [0.20, 0.30]);

Ts_list = [0.02, 0.05, 0.15, 0.25];
disc_max_r = zeros(size(Ts_list));
disc_poles = cell(size(Ts_list));
for k = 1:numel(Ts_list)
    Td_k = feedback(c2d(Clead, Ts_list(k), 'tustin') * c2d(G, Ts_list(k), 'zoh'), 1);
    pk = pole(Td_k);
    disc_poles{k} = pk;
    disc_max_r(k) = max(abs(pk));
end

report.part2.Ts_nom = Ts_nom;
report.part2.Phi_nom = sysd_nom.A;
report.part2.Gamma_nom = sysd_nom.B;
report.part2.Gd_nom = Gd_nom;
report.part2.Cd_tustin_nom = Cd_tustin_nom;
report.part2.Ts_crit = Ts_crit;
report.part2.Ts_list = Ts_list;
report.part2.disc_max_r = disc_max_r;
report.part2.disc_poles = disc_poles;

%% Part 3: Optimal Control (LQR, LQR-PD, LQR-PID, LQR + Observer)
Q_lqr = diag([10, 1]);
R_vals = [0.01, 0.1, 1, 10, 100];
nR = numel(R_vals);
lqr_K = zeros(nR, 2);
lqr_poles = zeros(nR, 2);
lqr_pm = zeros(nR, 1);
lqr_gm_lower = zeros(nR, 1);
lqr_peak_u = zeros(nR, 1);
lqr_ts_2pct = zeros(nR, 1);

x0_15 = [deg2rad(15); 0];
t_lqr = linspace(0, 2.5, 501);
t_lqr_fine = linspace(0, 4.0, 40001);
lqr_th = zeros(numel(t_lqr), nR);
lqr_u  = zeros(numel(t_lqr), nR);

for i = 1:nR
    [Ki, ~, Ei] = lqr(A, B, Q_lqr, R_vals(i));
    lqr_K(i, :) = Ki;
    lqr_poles(i, :) = sort(Ei.');
    mi = allmargin(ss(A, B, Ki, 0));
    lqr_pm(i) = mi.PhaseMargin(1);
    lqr_gm_lower(i) = mi.GainMargin(1);
    [~, ~, xi] = initial(ss(A - B*Ki, zeros(2,1), eye(2), zeros(2,1)), x0_15, t_lqr);
    lqr_th(:, i) = rad2deg(xi(:, 1));
    lqr_u(:, i)  = -(xi * Ki.');
    lqr_peak_u(i) = max(abs(lqr_u(:, i)));
    [~, ~, xf] = initial(ss(A - B*Ki, zeros(2,1), eye(2), zeros(2,1)), x0_15, t_lqr_fine);
    idx_set = find(abs(rad2deg(xf(:, 1))) > 0.3, 1, 'last');
    lqr_ts_2pct(i) = t_lqr_fine(idx_set + 1);
end

% LQR with integral augmentation (LQR-PID in I-PD form): z_dot = r - theta
Aa = [0, 1, 0; 8, -2, 0; -1, 0, 0];
Ba = [0; 1; 0];
Qa = diag([40, 4, 400]);
Ra = 1;
[Ka_pid, ~, Ea_pid] = lqr(Aa, Ba, Qa, Ra);
% u = -Ka(1)*theta - Ka(2)*theta_dot + (-Ka(3))*z  (note -Ka(3) > 0 is kI = sqrt(400) = 20)

% LQR (R=0.1) + pole-placed observer (L = [28; 177]) -> dynamic compensator C_{LQR+obs}(s)
K_lqr_01 = lqr_K(2, :);
Clqr_obs = ss(A - B*K_lqr_01 - L*C, L, K_lqr_01, 0);
m_lqr_obs = allmargin(Clqr_obs * G);

report.part3.Q = Q_lqr;
report.part3.R_vals = R_vals;
report.part3.K = lqr_K;
report.part3.poles = lqr_poles;
report.part3.PM = lqr_pm;
report.part3.GM_lower = lqr_gm_lower;
report.part3.peak_u = lqr_peak_u;
report.part3.ts_2pct = lqr_ts_2pct;
report.part3.pid_Kp = Ka_pid(1);
report.part3.pid_Kd = Ka_pid(2);
report.part3.pid_Ki = -Ka_pid(3);
report.part3.pid_poles = Ea_pid;
report.part3.lqr_obs_margins = m_lqr_obs;
report.part3.lqr_obs_tf = tf(Clqr_obs);

%% Part 4: Nonlinear Control (Feedback Linearization / Computed Torque)
r_large = deg2rad(120); % 120 deg setpoint
tspan_nl = [0, 3.0];

% Outer LQR-PID designed for feedback-linearized plant: theta_dd + 2*theta_d = v
Afl = [0, 1, 0; 0, -2, 0; -1, 0, 0];
Bfl = [0; 1; 0];
[Kfl_pid, ~, Efl_pid] = lqr(Afl, Bfl, diag([100, 10, 400]), 1);

ode_opts = odeset('RelTol', 1e-8, 'AbsTol', 1e-10);
[t_lin, y_lin] = ode45(@(t, x) [x(2); -2*x(2) + 8*sin(x(1)) + (-40*x(1) - 6*x(2) + 32*r_large)], tspan_nl, [0; 0], ode_opts);
[t_fl, y_fl] = ode45(@(t, x) [x(2); -2*x(2) + 8*sin(x(1)) + (-8*sin(x(1)) - 32*(x(1) - r_large) - 6*x(2))], tspan_nl, [0; 0], ode_opts);
[t_fl_mis, y_fl_mis] = ode45(@(t, x) [x(2); -2*x(2) + 9.6*sin(x(1)) + (-8*sin(x(1)) - 32*(x(1) - r_large) - 6*x(2))], tspan_nl, [0; 0], ode_opts);
[t_fl_pid, y_fl_pid] = ode45(@(t, x) [x(2); -2*x(2) + 9.6*sin(x(1)) + (-8*sin(x(1)) - Kfl_pid(1)*x(1) - Kfl_pid(2)*x(2) - Kfl_pid(3)*x(3)); r_large - x(1)], tspan_nl, [0; 0; 0], ode_opts);

report.part4.r_deg = 120;
report.part4.lin_ss_rad = y_lin(end, 1);
report.part4.lin_ss_deg = rad2deg(y_lin(end, 1));
report.part4.fl_ss_deg = rad2deg(y_fl(end, 1));
report.part4.fl_peak_deg = rad2deg(max(y_fl(:, 1)));
report.part4.fl_mis_ss_deg = rad2deg(y_fl_mis(end, 1));
report.part4.fl_pid_ss_deg = rad2deg(y_fl_pid(end, 1));
report.part4.fl_pid_peak_deg = rad2deg(max(y_fl_pid(:, 1)));
report.part4.fl_peak_u = max(abs(-8*sin(y_fl(:,1)) - 32*(y_fl(:,1) - r_large) - 6*y_fl(:,2)));
report.part4.fl_pid_peak_u = max(abs(-8*sin(y_fl_pid(:,1)) - Kfl_pid(1)*y_fl_pid(:,1) - Kfl_pid(2)*y_fl_pid(:,2) - Kfl_pid(3)*y_fl_pid(:,3)));
report.part4.static_hold_u_mis = -9.6 * sin(r_large);
report.part4.Kfl_pid = [Kfl_pid(1), Kfl_pid(2), -Kfl_pid(3)];
report.part4.Efl_pid = Efl_pid;
% Local stability polynomial at mismatched I-PD equilibrium theta = 120 deg
report.part4.mis_ipd_poly = [1, 2 + Kfl_pid(2), Kfl_pid(1) - 1.6*cos(r_large), -Kfl_pid(3)];
report.part4.mis_ipd_roots = roots(report.part4.mis_ipd_poly);

if ~makeFigures
    return;
end

%% Generate Publication-Quality Vector SVG (and PNG) Figures
outDir = fullfile(fileparts(mfilename('fullpath')), 'figures');
if ~isfolder(outDir)
    mkdir(outDir);
end

makeFig1(outDir, A, B, C, K, L, Cobs, Clead);
makeFig2(outDir, A, B, K, Ts_nom);
makeFig3(outDir, A, B, C, G, Clead, Ts_crit);
makeFig4(outDir, A, B, C, t_lqr, lqr_th, lqr_u, R_vals, lqr_K, Ka_pid);
makeFig5(outDir, r_large, t_lin, y_lin, t_fl, y_fl, t_fl_mis, y_fl_mis, t_fl_pid, y_fl_pid, Kfl_pid);
end

%% ========================================================================
%  Figure Helpers
%  ========================================================================
function f = makeCanvas(w, h)
f = figure('Visible', 'off', 'Color', 'white', 'Position', [80, 80, w, h]);
set(f, 'DefaultAxesFontName', 'Helvetica', 'DefaultAxesFontSize', 10.5, ...
       'DefaultTextFontName', 'Helvetica', 'DefaultLineLineWidth', 1.7);
end

function saveFig(f, outDir, name)
base = fullfile(outDir, name);
exportgraphics(f, [base '.svg'], 'ContentType', 'vector');
exportgraphics(f, [base '.png'], 'Resolution', 180);
close(f);
end

function c = palette()
c.blue   = [0.12, 0.37, 0.67];
c.red    = [0.80, 0.20, 0.18];
c.green  = [0.13, 0.55, 0.32];
c.orange = [0.88, 0.48, 0.08];
c.purple = [0.49, 0.25, 0.65];
c.gray   = [0.42, 0.45, 0.48];
c.light  = [0.89, 0.94, 0.98];
end

%% Figure 1: Observer State Tracking & Observer-Based Compensator Bode Plot
function makeFig1(outDir, A, B, C, K, L, Cobs, Clead)
col = palette();
% Simulate true + estimated states from theta(0) = 15 deg, theta_dot(0) = 0, xhat(0) = [0; 0]
Acl_full = [A, -B*K; L*C, A - B*K - L*C];
t = linspace(0, 1.8, 500);
[~, ~, X] = initial(ss(Acl_full, zeros(4,1), eye(4), zeros(4,1)), [deg2rad(15); 0; 0; 0], t);

f = makeCanvas(980, 440);
tl = tiledlayout(f, 2, 2, 'TileSpacing', 'compact', 'Padding', 'compact');

% Top-left: Angle theta vs theta_hat
ax1 = nexttile(tl, 1); hold(ax1, 'on'); grid(ax1, 'on');
plot(ax1, t, rad2deg(X(:,1)), '-', 'Color', col.blue, 'LineWidth', 2.0, 'DisplayName', 'True $\theta(t)$');
plot(ax1, t, rad2deg(X(:,3)), '--', 'Color', col.orange, 'LineWidth', 1.9, 'DisplayName', 'Estimated $\hat{\theta}(t)$');
yline(ax1, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
ylabel(ax1, 'Angle (deg)');
title(ax1, '(a) Observer-based balancing: angle and velocity');
legend(ax1, 'Location', 'northeast', 'Box', 'on', 'Interpreter', 'latex');
xlim(ax1, [0, 1.8]); ylim(ax1, [-4, 17]);

% Bottom-left: Velocity theta_dot vs theta_dot_hat
ax3 = nexttile(tl, 3); hold(ax3, 'on'); grid(ax3, 'on');
plot(ax3, t, rad2deg(X(:,2)), '-', 'Color', col.blue, 'LineWidth', 2.0, 'DisplayName', 'True $\dot{\theta}(t)$');
plot(ax3, t, rad2deg(X(:,4)), '--', 'Color', col.orange, 'LineWidth', 1.9, 'DisplayName', 'Estimated $\hat{\dot{\theta}}(t)$');
yline(ax3, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
xlabel(ax3, 'Time t (s)'); ylabel(ax3, 'Angular rate (deg/s)');
legend(ax3, 'Location', 'southeast', 'Box', 'on', 'Interpreter', 'latex');
xlim(ax3, [0, 1.8]);

% Right column: Bode Magnitude & Phase of C_obs(s) vs C_lead(s)
w = logspace(-1, 2.5, 600);
[mag_o, ph_o] = bode(Cobs, w);
[mag_l, ph_l] = bode(Clead, w);
mag_o = squeeze(mag_o); ph_o = squeeze(ph_o);
mag_l = squeeze(mag_l); ph_l = squeeze(ph_l);

ax2 = nexttile(tl, 2); hold(ax2, 'on'); grid(ax2, 'on');
set(ax2, 'XScale', 'log');
plot(ax2, w, 20*log10(mag_o), '-', 'Color', col.purple, 'LineWidth', 2.0, 'DisplayName', 'Observer compensator C_{obs}(s)');
plot(ax2, w, 20*log10(mag_l), '--', 'Color', col.green, 'LineWidth', 1.9, 'DisplayName', 'Classical lead C_{lead}(s)');
ylabel(ax2, 'Magnitude (dB)');
title(ax2, '(b) Equivalent compensator frequency response');
legend(ax2, 'Location', 'southwest', 'Box', 'on');
xlim(ax2, [0.1, 300]); ylim(ax2, [10, 48]);

ax4 = nexttile(tl, 4); hold(ax4, 'on'); grid(ax4, 'on');
set(ax4, 'XScale', 'log');
plot(ax4, w, ph_o, '-', 'Color', col.purple, 'LineWidth', 2.0, 'DisplayName', 'C_{obs}(s)');
plot(ax4, w, ph_l, '--', 'Color', col.green, 'LineWidth', 1.9, 'DisplayName', 'C_{lead}(s)');
yline(ax4, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
xlabel(ax4, 'Frequency \omega (rad/s)'); ylabel(ax4, 'Phase (deg)');
xlim(ax4, [0.1, 300]); ylim(ax4, [-90, 50]);

saveFig(f, outDir, 'fig1_observer_and_compensator');
end

%% Figure 2: s-Plane to z-Plane Stability Mapping (z = exp(s*Ts))
function makeFig2(outDir, A, B, K, Ts)
col = palette();
ol_s = eig(A);
cl_s = eig(A - B*K);
ol_z = exp(ol_s * Ts);
cl_z = exp(cl_s * Ts);

f = makeCanvas(940, 420);
tl = tiledlayout(f, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');

% Left: s-plane
ax1 = nexttile(tl, 1); hold(ax1, 'on'); grid(ax1, 'on');
fill(ax1, [-8, 0, 0, -8], [-10, -10, 10, 10], col.light, 'EdgeColor', 'none', 'HandleVisibility', 'off');
xline(ax1, 0, '-', 'Color', col.red, 'LineWidth', 1.6, 'HandleVisibility', 'off');
yline(ax1, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');

% Constant zeta rays (zeta = 0.3 and 0.707)
for zeta = [0.3, 1/sqrt(2)]
    wn = linspace(0, 10, 200);
    sr = -zeta * wn;
    si = wn * sqrt(1 - zeta^2);
    plot(ax1, sr, si, '--', 'Color', [0.55, 0.60, 0.66], 'LineWidth', 1.0, 'HandleVisibility', 'off');
    plot(ax1, sr, -si, '--', 'Color', [0.55, 0.60, 0.66], 'LineWidth', 1.0, 'HandleVisibility', 'off');
end
text(ax1, -7.4, 8.6, 'Stable: Re(s) < 0', 'Color', col.blue, 'FontWeight', 'bold', 'FontSize', 10);
text(ax1, 0.4, 8.6, 'Unstable', 'Color', col.red, 'FontWeight', 'bold', 'FontSize', 10);
text(ax1, -6.4, 6.9, '\zeta = 0.71', 'Color', [0.35, 0.40, 0.46], 'FontSize', 9);
text(ax1, -2.9, 8.5, '\zeta = 0.3', 'Color', [0.35, 0.40, 0.46], 'FontSize', 9);

plot(ax1, real(ol_s), imag(ol_s), 'x', 'Color', col.red, 'MarkerSize', 10, 'LineWidth', 2.2, 'DisplayName', 'Open-loop poles (+2, -4)');
plot(ax1, real(cl_s), imag(cl_s), 'o', 'Color', col.blue, 'MarkerFaceColor', col.blue, 'MarkerSize', 7.5, 'DisplayName', 'Closed-loop poles (-4 \pm 4j)');
xlabel(ax1, 'Re(s) (rad/s)'); ylabel(ax1, 'Im(s) (rad/s)');
title(ax1, '(a) Continuous-time s-plane');
legend(ax1, 'Location', 'southwest', 'Box', 'on');
xlim(ax1, [-8, 3.5]); ylim(ax1, [-10, 10]);

% Right: z-plane
ax2 = nexttile(tl, 2); hold(ax2, 'on'); grid(ax2, 'on'); axis(ax2, 'equal');
ang = linspace(0, 2*pi, 400);
fill(ax2, cos(ang), sin(ang), col.light, 'EdgeColor', 'none', 'HandleVisibility', 'off');
plot(ax2, cos(ang), sin(ang), '-', 'Color', col.red, 'LineWidth', 1.6, 'HandleVisibility', 'off');
xline(ax2, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
yline(ax2, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');

% Mapped constant-zeta spirals for omega_d*Ts in [0, pi]
for zeta = [0.3, 1/sqrt(2)]
    wdT = linspace(0, pi, 300);
    sT = -zeta/sqrt(1 - zeta^2) * wdT + 1i * wdT;
    zp = exp(sT);
    plot(ax2, real(zp), imag(zp), '--', 'Color', [0.55, 0.60, 0.66], 'LineWidth', 1.0, 'HandleVisibility', 'off');
    plot(ax2, real(zp), -imag(zp), '--', 'Color', [0.55, 0.60, 0.66], 'LineWidth', 1.0, 'HandleVisibility', 'off');
end
text(ax2, -0.78, 0.50, 'Stable:', 'Color', col.blue, 'FontWeight', 'bold', 'FontSize', 10);
text(ax2, -0.78, 0.34, '|z| < 1', 'Color', col.blue, 'FontWeight', 'bold', 'FontSize', 10);
text(ax2, 0.56, 1.03, 'Unstable: |z| > 1', 'Color', col.red, 'FontWeight', 'bold', 'FontSize', 9.5);
text(ax2, 0.16, 0.56, '\zeta = 0.3', 'Color', [0.35, 0.40, 0.46], 'FontSize', 9);
text(ax2, 0.34, 0.18, '\zeta = 0.71', 'Color', [0.35, 0.40, 0.46], 'FontSize', 9);

plot(ax2, real(ol_z), imag(ol_z), 'x', 'Color', col.red, 'MarkerSize', 10, 'LineWidth', 2.2, 'DisplayName', 'Open-loop (1.105, 0.819)');
plot(ax2, real(cl_z), imag(cl_z), 'o', 'Color', col.blue, 'MarkerFaceColor', col.blue, 'MarkerSize', 7.5, 'DisplayName', 'Closed-loop (0.802 \pm 0.163j)');
xlabel(ax2, 'Re(z)'); ylabel(ax2, 'Im(z)');
title(ax2, sprintf('(b) Discrete-time z-plane (z = e^{sT_s}, T_s = %.2f s)', Ts));
legend(ax2, 'Location', 'southwest', 'Box', 'on');
xlim(ax2, [-1.22, 1.38]); ylim(ax2, [-1.22, 1.22]);

saveFig(f, outDir, 'fig2_s_to_z_mapping');
end

%% Figure 3: Sampled-Data Balancing Across Sampling Rates & z-Plane Pole Migration
function makeFig3(outDir, A, B, C, G, Clead, Ts_crit)
col = palette();
x0 = [deg2rad(15); 0];
t_end = 2.0;

% Continuous-time baseline: closed loop with Clead(s) = 160(s+5)/(s+20) regulating theta -> 0
% Realize Clead(s) = 160 - 2400/(s + 20) => xc_dot = -20*xc + e, u = -2400*xc + 160*e, e = -theta
% State: [theta; theta_dot; xc]
A_cont = [A - 160*B*C, -2400*B; -C, -20];
t_c = linspace(0, t_end, 600);
[~, ~, Xc] = initial(ss(A_cont, zeros(3,1), eye(3), zeros(3,1)), [x0; 0], t_c);
th_c = rad2deg(Xc(:, 1));

% Exact inter-sample continuous simulation for ZOH plant + Tustin Clead
Ts_show = [0.02, 0.05, 0.15, 0.25];
styles = {'-', '-.', '--', '-'};
colors = {col.blue, col.green, col.orange, col.red};
labels = {'T_s = 0.02 s (50 Hz)', 'T_s = 0.05 s (20 Hz)', 'T_s = 0.15 s (6.7 Hz)', 'T_s = 0.25 s (4.0 Hz, unstable)'};

f = makeCanvas(980, 430);
tl = tiledlayout(f, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');

% Left panel: Continuous arm angle theta(t) under digital control
ax1 = nexttile(tl, 1); hold(ax1, 'on'); grid(ax1, 'on');
plot(ax1, t_c, th_c, 'k:', 'LineWidth', 2.0, 'DisplayName', 'Continuous C_{lead}(s)');

for idx = 1:numel(Ts_show)
    Ts = Ts_show(idx);
    Cd = c2d(Clead, Ts, 'tustin');
    [numd, dend] = tfdata(Cd, 'v');
    % Normalize: u[k] = -a1*u[k-1] + b0*e[k] + b1*e[k-1]
    b0 = numd(1)/dend(1); b1 = numd(2)/dend(1); a1 = dend(2)/dend(1);

    nSteps = ceil(t_end / Ts);
    sub = 20;
    dt = Ts / sub;
    sys_sub = c2d(ss(A, B, C, 0), dt, 'zoh');
    Phis = sys_sub.A; Gams = sys_sub.B;

    t_vec = zeros(nSteps*sub + 1, 1);
    th_vec = zeros(nSteps*sub + 1, 1);
    xk = x0;
    u_prev = 0; e_prev = 0;
    t_vec(1) = 0; th_vec(1) = rad2deg(xk(1));
    ptr = 1;
    for k = 1:nSteps
        ek = -xk(1); % regulation: r = 0
        uk = -a1*u_prev + b0*ek + b1*e_prev;
        e_prev = ek; u_prev = uk;
        for m = 1:sub
            xk = Phis*xk + Gams*uk;
            ptr = ptr + 1;
            t_vec(ptr) = (k - 1)*Ts + m*dt;
            th_vec(ptr) = rad2deg(xk(1));
        end
    end
    plot(ax1, t_vec, th_vec, styles{idx}, 'Color', colors{idx}, 'LineWidth', 1.85, 'DisplayName', labels{idx});
end
yline(ax1, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
xlabel(ax1, 'Time t (s)'); ylabel(ax1, 'Arm angle \theta(t) (deg)');
title(ax1, '(a) Balancing from 15^\circ at decreasing sample rates');
legend(ax1, 'Location', 'southwest', 'Box', 'on', 'FontSize', 8.8);
xlim(ax1, [0, 1.8]); ylim(ax1, [-44, 32]);

% Right panel: z-plane closed-loop pole migration as Ts increases
ax2 = nexttile(tl, 2); hold(ax2, 'on'); grid(ax2, 'on'); axis(ax2, 'equal');
ang = linspace(0, 2*pi, 400);
fill(ax2, cos(ang), sin(ang), col.light, 'EdgeColor', 'none', 'HandleVisibility', 'off');
plot(ax2, cos(ang), sin(ang), '-', 'Color', col.red, 'LineWidth', 1.6, 'DisplayName', 'Unit circle |z| = 1');
xline(ax2, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
yline(ax2, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');

% Sweep Ts finely to draw smooth trajectory of complex pole pair
Ts_sweep = linspace(0.015, 0.27, 120);
p_upper = zeros(size(Ts_sweep));
p_real  = zeros(size(Ts_sweep));
for i = 1:numel(Ts_sweep)
    pk = pole(feedback(c2d(Clead, Ts_sweep(i), 'tustin') * c2d(G, Ts_sweep(i), 'zoh'), 1));
    [~, imax] = max(imag(pk));
    [~, ireal] = min(abs(imag(pk)));
    p_upper(i) = pk(imax);
    p_real(i)  = pk(ireal);
end
plot(ax2, real(p_upper), imag(p_upper), '-', 'Color', [0.35, 0.38, 0.42], 'LineWidth', 1.4, 'HandleVisibility', 'off');
plot(ax2, real(p_upper), -imag(p_upper), '-', 'Color', [0.35, 0.38, 0.42], 'LineWidth', 1.4, 'HandleVisibility', 'off');
plot(ax2, real(p_real), zeros(size(p_real)), '-', 'Color', [0.55, 0.58, 0.62], 'LineWidth', 1.2, 'HandleVisibility', 'off');

% Mark specific Ts points
offsets = [0.06, 0.08; 0.07, 0.06; 0.06, 0.06; -0.44, 0.08];
for idx = 1:numel(Ts_show)
    Ts = Ts_show(idx);
    pk = pole(feedback(c2d(Clead, Ts, 'tustin') * c2d(G, Ts, 'zoh'), 1));
    [~, imax] = max(imag(pk));
    p_mark = pk(imax);
    plot(ax2, real(pk), imag(pk), 'o', 'Color', colors{idx}, 'MarkerFaceColor', colors{idx}, ...
         'MarkerSize', 6.8, 'DisplayName', sprintf('T_s = %.2f s', Ts));
    text(ax2, real(p_mark) + offsets(idx,1), imag(p_mark) + offsets(idx,2), ...
         sprintf('%.2f s', Ts), 'Color', colors{idx}, 'FontSize', 9, 'FontWeight', 'bold');
end

% Mark critical crossing
pk_c = pole(feedback(c2d(Clead, Ts_crit, 'tustin') * c2d(G, Ts_crit, 'zoh'), 1));
[~, imax_c] = max(imag(pk_c));
plot(ax2, real(pk_c(imax_c)), imag(pk_c(imax_c)), 'dk', 'MarkerFaceColor', 'y', 'MarkerSize', 8, ...
     'DisplayName', sprintf('T_{s,crit} = %.3f s', Ts_crit));

xlabel(ax2, 'Re(z)'); ylabel(ax2, 'Im(z)');
title(ax2, '(b) Closed-loop poles migrating across |z| = 1');
legend(ax2, 'Location', 'southwest', 'Box', 'on', 'FontSize', 8.5);
xlim(ax2, [-1.18, 1.32]); ylim(ax2, [-1.18, 1.18]);

saveFig(f, outDir, 'fig3_discrete_sampling_effects');
end

%% Figure 4: LQR Weighting Trade-Off & Augmented LQR-PID Disturbance Rejection
function makeFig4(outDir, A, B, C, t_lqr, lqr_th, lqr_u, R_vals, lqr_K, Ka_pid)
col = palette();

f = makeCanvas(980, 440);
tl = tiledlayout(f, 2, 2, 'TileSpacing', 'compact', 'Padding', 'compact');

% Left column: LQR Q/R sweep (show R = 0.01, 0.1, 1, 10)
idx_show = [1, 2, 3, 4];
cols = {col.purple, col.blue, col.green, col.orange};
ls   = {'-', '--', '-.', ':'};

ax1 = nexttile(tl, 1); hold(ax1, 'on'); grid(ax1, 'on');
for j = 1:numel(idx_show)
    i = idx_show(j);
    plot(ax1, t_lqr, lqr_th(:, i), ls{j}, 'Color', cols{j}, 'LineWidth', 1.9, ...
         'DisplayName', sprintf('R = %g', R_vals(i)));
end
yline(ax1, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
ylabel(ax1, 'Angle \theta(t) (deg)');
title(ax1, '(a) LQR trade-off: speed vs. torque (Q = diag(10, 1))');
legend(ax1, 'Location', 'northeast', 'Box', 'on');
xlim(ax1, [0, 2.5]); ylim(ax1, [-1, 16]);

ax3 = nexttile(tl, 3); hold(ax3, 'on'); grid(ax3, 'on');
for j = 1:numel(idx_show)
    i = idx_show(j);
    plot(ax3, t_lqr, lqr_u(:, i), ls{j}, 'Color', cols{j}, 'LineWidth', 1.9, ...
         'DisplayName', sprintf('R = %g', R_vals(i)));
end
yline(ax3, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
xlabel(ax3, 'Time t (s)'); ylabel(ax3, 'Motor torque u(t) (N\cdotm)');
xlim(ax3, [0, 2.5]); ylim(ax3, [-12, 1.5]);

% Right column (spanning both rows): LQR-PD vs LQR-PID (I-PD) step + load torque disturbance
axR = nexttile(tl, 2, [2, 1]); hold(axR, 'on'); grid(axR, 'on');
r_deg = 10; r_rad = deg2rad(r_deg);
t_dist = 3.0; d_load = -2.0; % -2 N*m load disturbance at t = 3 s
K_pd = lqr_K(2, :); % R = 0.1
Nbar_pd = -1 / (C * ((A - B*K_pd) \ B));

ode_opts = odeset('RelTol', 1e-8, 'AbsTol', 1e-10);
d_fn = @(t) d_load * (t >= t_dist);

[t_pd, x_pd] = ode45(@(t, x) A*x + B*(-K_pd*x + Nbar_pd*r_rad + d_fn(t)), [0, 7.0], [0; 0], ode_opts);
Aa = [0, 1, 0; 8, -2, 0; -1, 0, 0];
Ba = [0; 1; 0];
[t_pid, x_pid] = ode45(@(t, x) Aa*x + Ba*(-Ka_pid*x + d_fn(t)) + [0; 0; r_rad], [0, 7.0], [0; 0; 0], ode_opts);

yline(axR, r_deg, ':', 'Color', col.gray, 'LineWidth', 1.4, 'DisplayName', 'Reference r = 10^\circ');
xline(axR, t_dist, '--', 'Color', [0.55, 0.55, 0.55], 'LineWidth', 1.2, 'HandleVisibility', 'off');
plot(axR, t_pd, rad2deg(x_pd(:, 1)), '--', 'Color', col.red, 'LineWidth', 2.0, 'DisplayName', 'LQR-PD (R = 0.1)');
plot(axR, t_pid, rad2deg(x_pid(:, 1)), '-', 'Color', col.blue, 'LineWidth', 2.1, 'DisplayName', 'Augmented LQR I-PD');

text(axR, 3.12, 11.7, 'Load torque d = -2 N\cdotm', 'Color', [0.35, 0.35, 0.35], 'FontSize', 9.3);
text(axR, 4.35, 2.25, 'LQR-PD sags to 1.05^\circ', 'Color', col.red, 'FontSize', 9.2, 'FontWeight', 'bold');
text(axR, 4.75, 7.9, 'LQR I-PD recovers 10.0^\circ', 'Color', col.blue, 'FontSize', 9.2, 'FontWeight', 'bold');

xlabel(axR, 'Time t (s)'); ylabel(axR, 'Arm angle \theta(t) (deg)');
title(axR, '(b) Step tracking and disturbance rejection: LQR-PD vs. LQR I-PD');
legend(axR, 'Location', 'northwest', 'Box', 'on');
xlim(axR, [0, 7.0]); ylim(axR, [-0.8, 13.5]);

saveFig(f, outDir, 'fig4_lqr_tradeoff_and_pid');
end

%% Figure 5: Nonlinear Large-Angle Tracking (Linearized vs. Feedback Linearization)
function makeFig5(outDir, r_large, t_lin, y_lin, t_fl, y_fl, t_fl_mis, y_fl_mis, t_fl_pid, y_fl_pid, Kfl_pid)
col = palette();

% Compute control torques along each trajectory
u_lin = -40*y_lin(:,1) - 6*y_lin(:,2) + 32*r_large;
u_fl  = -8*sin(y_fl(:,1)) - 32*(y_fl(:,1) - r_large) - 6*y_fl(:,2);
u_mis = -8*sin(y_fl_mis(:,1)) - 32*(y_fl_mis(:,1) - r_large) - 6*y_fl_mis(:,2);
u_pid = -8*sin(y_fl_pid(:,1)) - Kfl_pid(1)*y_fl_pid(:,1) - Kfl_pid(2)*y_fl_pid(:,2) - Kfl_pid(3)*y_fl_pid(:,3);

f = makeCanvas(980, 420);
tl = tiledlayout(f, 1, 2, 'TileSpacing', 'compact', 'Padding', 'compact');

% Left: Angle trajectory
ax1 = nexttile(tl, 1); hold(ax1, 'on'); grid(ax1, 'on');
yline(ax1, 120, ':', 'Color', col.gray, 'LineWidth', 1.4, 'DisplayName', 'Command r = 120^\circ');
plot(ax1, t_lin, rad2deg(y_lin(:,1)), '--', 'Color', col.red, 'LineWidth', 2.0, ...
     'DisplayName', 'Linearized state feedback (Part 1)');
plot(ax1, t_fl, rad2deg(y_fl(:,1)), '-', 'Color', col.blue, 'LineWidth', 2.1, ...
     'DisplayName', 'Feedback lin. + PD (nominal)');
plot(ax1, t_fl_mis, rad2deg(y_fl_mis(:,1)), '-.', 'Color', col.orange, 'LineWidth', 1.9, ...
     'DisplayName', 'Feedback lin. + PD (20% gravity error)');
plot(ax1, t_fl_pid, rad2deg(y_fl_pid(:,1)), '-', 'Color', col.green, 'LineWidth', 2.0, ...
     'DisplayName', 'Feedback lin. + LQR I-PD (20% gravity error)');

text(ax1, 1.92, 100.5, '13.0^\circ steady-state error', 'Color', col.red, 'FontSize', 9.2, 'FontWeight', 'bold');
xlabel(ax1, 'Time t (s)'); ylabel(ax1, 'Arm angle \theta(t) (deg)');
title(ax1, '(a) Large-angle step on the true nonlinear arm');
legend(ax1, 'Location', 'southeast', 'Box', 'on', 'FontSize', 8.5);
xlim(ax1, [0, 3.0]); ylim(ax1, [0, 140]);

% Right: Motor torque
ax2 = nexttile(tl, 2); hold(ax2, 'on'); grid(ax2, 'on');
plot(ax2, t_lin, u_lin, '--', 'Color', col.red, 'LineWidth', 1.9, 'DisplayName', 'Linearized (Part 1)');
plot(ax2, t_fl, u_fl, '-', 'Color', col.blue, 'LineWidth', 2.0, 'DisplayName', 'Feedback lin. + PD');
plot(ax2, t_fl_mis, u_mis, '-.', 'Color', col.orange, 'LineWidth', 1.85, 'DisplayName', 'Feedback lin. + PD (20% gravity error)');
plot(ax2, t_fl_pid, u_pid, '-', 'Color', col.green, 'LineWidth', 1.95, 'DisplayName', 'Feedback lin. + LQR I-PD (20% gravity error)');
yline(ax2, 0, ':', 'Color', col.gray, 'HandleVisibility', 'off');
xlabel(ax2, 'Time t (s)'); ylabel(ax2, 'Motor torque u(t) (N\cdotm)');
title(ax2, '(b) Required actuator torque');
legend(ax2, 'Location', 'northeast', 'Box', 'on', 'FontSize', 8.8);
xlim(ax2, [0, 3.0]); ylim(ax2, [-24, 75]);

saveFig(f, outDir, 'fig5_feedback_linearization');
end
