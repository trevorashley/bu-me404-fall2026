% ME404 Problem Set 5: MATLAB verification for the answer key.
% Requires MATLAB with Control System Toolbox and ps5_servo.m on the path.
% Run ps5_answers from the ps5 folder. Expected values are in the comments.

s = tf('s');

%% Problem 1: L0 = (s+3)/[s(s+2)]
L01 = (s+3)/(s*(s+2));
figure('Name','Problem 1'); rlocus(L01); axis equal; hold on
plot(-3+sqrt(3)*[1 -1],[0 0],'rd','MarkerFaceColor','r')         % break points
plot([-2 -2],sqrt(2)*[1 -1],'bs','MarkerFaceColor','b')          % K = 2
title('Problem 1: gain locus, K \geq 0')
disp('Problem 1: poles at K = 2 (expected -2 +- 1.4142j):'); disp(rlocus(L01,2))
fprintf('   break-point gains: %.4f, %.4f (expected 0.5359, 7.4641)\n', ...
    1/abs(evalfr(L01,-3+sqrt(3))), 1/abs(evalfr(L01,-3-sqrt(3))));

%% Problem 2: L0 = 1/[(s+1)(s^2+4s+8)]
L02 = 1/((s+1)*(s^2+4*s+8));
figure('Name','Problem 2'); rlocus(L02); axis equal; hold on
plot([0 0],sqrt(12)*[1 -1],'rd','MarkerFaceColor','r')
title('Problem 2: gain locus, crossing at K = 52, \omega = 2\surd3')
disp('Problem 2: poles at K = 52 (expected -5, +-3.4641j):'); disp(rlocus(L02,52))

%% Problem 3: geometry locus 1 + beta*L0beta = 0 with Dc = 3, J = 1
L0beta = -3*(s+1)^2/(s^2+2*s+4)^2;    % keep the negative multiplier
betas = [0.5 1 1.2 1.5];
figure('Name','Problem 3'); hold on
R = rlocus(L0beta,linspace(0,6,3000));
plot(real(R.'),imag(R.'),'Color',[0.15 0.35 0.65])
Rphys = rlocus(L0beta,linspace(0.5,1.5,200));
plot(real(Rphys.'),imag(Rphys.'),'Color',[0.95 0.7 0.2],'LineWidth',4)
mk = {'o','s','^','v'};
fprintf('Problem 3(d): closed-loop roots and slow-pair damping\n');
for k = 1:4
    G = ((1-betas(k))*s^2 + (2-2*betas(k))*s + 4-betas(k))/((s+1)^2*(s^2+2*s+4));
    r = pole(feedback(3*G,1));
    plot(real(r),imag(r),mk{k},'MarkerSize',8,'LineWidth',1.5)
    [~,i] = max(real(r));
    fprintf('   beta = %.1f: zeros %s | poles %s | zeta = %.4f\n', betas(k), ...
        mat2str(zero(G).',4), mat2str(r.',4), -real(r(i))/abs(r(i)));
end
plot(real(pole(L0beta)),imag(pole(L0beta)),'kx', ...
     real(zero(L0beta)),imag(zero(L0beta)),'ko','MarkerSize',10,'LineWidth',1.5)
xline(0,'k:'); yline(0,'k:'); axis equal; grid on
xlim([-4 2]); ylim([-2.4 2.4])
xlabel('Real part (s^{-1})'); ylabel('Imaginary part (s^{-1})')
title('Problem 3: geometry-parameter locus in \beta, D_c = 3, J = 1')
legend('','','','','','0.5 \leq \beta \leq 1.5','','','','','\beta = 0.5','\beta = 1', ...
    '\beta = 1.2','\beta = 1.5','Location','eastoutside')
% Expected zeta: 0.2327, 0.0890, 0.0354, -0.0443 (unstable at beta = 1.5).

% Problem 3(e): J = 0.25, beta = 0.5
Ge = (-0.25*s^2 + s + 3.5)/((s+1)^2*(0.25*s^2+2*s+4));
fprintf('Problem 3(e): zeros %s, poles %s\n', mat2str(zero(Ge).',4), ...
    mat2str(pole(feedback(3*Ge,1)).',4));
% Expected zeros 6.2426, -2.2426; poles -6.3296, -2.4364, -0.6170 +- 1.8386j.

%% Problem 4(a,b): shared PID gain locus and unfiltered gain comparison
L0lam = (5*s^2+8*s+4)/(s^2*(s+1));
lambdas = [0.25 0.5 1];
figure('Name','Problem 4 gain locus'); rlocus(L0lam); hold on
Q = rlocus(L0lam,lambdas);
plot(real(Q(:)),imag(Q(:)),'rs','MarkerSize',8,'LineWidth',1.5)
title('Problem 4: gain locus in \lambda')
figure('Name','Problem 4 gain steps'); hold on
for k = 1:3
    z = ps5_servo(lambdas(k),Inf);
    plot(z.t,z.yStep,'LineWidth',1.2)
end
xlim([0 12]); yline(1,'k:'); yline(0.99,'k--'); yline(1.01,'k--'); grid on
xlabel('Time (s)'); ylabel('Noise-free true output')
legend('\lambda = 0.25','\lambda = 0.5','\lambda = 1')
% Expected overshoot/settling: 24.8%/8.67 s, 15.8%/4.25 s, 9.31%/3.68 s.

%% Problem 4(c-e): filter-parameter locus and filter comparison at lambda = 1
lambda = 1;
L0p = (s^3 + (1+5*lambda)*s^2 + 8*lambda*s + 4*lambda)/(s^3*(s+1));
pcrit = (3+2*sqrt(5))/11;  wc = sqrt(1+sqrt(5));
for view = 1:2
    figure('Name',sprintf('Problem 4 filter locus, view %d',view))
    R = rlocus(L0p,[logspace(-5,0,2000) linspace(1,30,2000) logspace(log10(30),3,500)]);
    plot(real(R.'),imag(R.'),'.','Color',[0.15 0.35 0.65],'MarkerSize',3); hold on
    plot(real(pole(L0p)),imag(pole(L0p)),'kx', ...
         real(zero(L0p)),imag(zero(L0p)),'ko','MarkerSize',9,'LineWidth',1.5)
    plot([-0.773802 -9.063428],[0 0],'rd','MarkerFaceColor','r')
    plot([0 0],wc*[1 -1],'ms','MarkerFaceColor','m')
    xline(0,'k:'); yline(0,'k:'); grid on
    xlabel('Real part (s^{-1})'); ylabel('Imaginary part (s^{-1})')
    title('Problem 4: filter-parameter locus in p, \lambda = 1')
    if view == 2, xlim([-1.5 0.5]); ylim([-2.5 2.5]); else, xlim([-22 3]); ylim([-8 8]); end
end
fprintf('Problem 4(c): poles at p_crit = %.6f (expected +-%.6fj):\n',pcrit,wc);
disp(rlocus(L0p,pcrit))

pValues = [Inf 8 12 20];
labels = {'Unfiltered','p = 8','p = 12','p = 20'};
response = cell(size(pValues));
metrics = zeros(numel(pValues),3);
for k = 1:numel(pValues)
    response{k} = ps5_servo(lambda,pValues(k));
    z = response{k};
    metrics(k,:) = [z.stepInfo.Overshoot, z.stepInfo.SettlingTime, z.errorStd];
end
comparison = array2table(metrics,'VariableNames', ...
    {'Overshoot_percent','SettlingTime_s','OutputErrorStd'},'RowNames',labels)
% Expected: 9.31/3.68/0.00222, 21.35/3.49/0.000589, 14.20/3.55/0.000855,
%           10.67/3.60/0.00127.
figure('Name','Problem 4 filter comparison'); tiledlayout(2,1)
nexttile; hold on
for k = 1:numel(response), plot(response{k}.t,response{k}.yStep,'LineWidth',1.2); end
xlim([0 8]); yline(1,'k:'); yline(0.99,'k--'); yline(1.01,'k--'); grid on
xlabel('Time (s)'); ylabel('Noise-free true output'); legend(labels,'Location','best')
nexttile; hold on
for k = 1:numel(response)
    z = response{k}; plot(z.t(z.keep),z.y(z.keep))
end
xlim([20 30]); yline(1,'k:'); grid on
xlabel('Time (s)'); ylabel('True noisy output')
title('Retained interval: 20 <= t < 60 s (first 10 s shown)'); legend(labels,'Location','best')
