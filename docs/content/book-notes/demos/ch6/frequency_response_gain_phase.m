function report = frequency_response_gain_phase(makeFigures)
%FREQUENCY_RESPONSE_GAIN_PHASE Bode's slope rule and FPE Example 6.14.
%   REPORT = FREQUENCY_RESPONSE_GAIN_PHASE(false) computes without plotting.
%   With no argument, also export five figures in SVG and PNG.
if nargin == 0
    makeFigures = true;
end

s = tf('s');
G = 1/s^2;
report.target = 0.2;                           % rad/s
report.zeroBreak = report.target/4;
report.TD = 1/report.zeroBreak;
Dc = 1 + report.TD*s;
report.sketchMagnitude = report.TD/report.target;
report.exactMagnitude = abs(evalfr(Dc*G,1i*report.target));
report.K = 1/report.sketchMagnitude;
report.L = report.K*Dc*G;
report.T = feedback(report.L,1);
report.S = feedback(1,report.L);
report.poles = pole(report.T);

report.wc = fzero(@(w) abs(evalfr(report.L,1i*w))-1,[0.1 0.4]);
report.pm = 180 + rad2deg(angle(evalfr(report.L,1i*report.wc)));
report.gm = margin(report.L);
halfPower = 1/sqrt(2);
report.wBW = fzero(@(w) abs(evalfr(report.T,1i*w))-dcgain(report.T)*halfPower,[0.2 0.4]);
report.wDRB = fzero(@(w) abs(evalfr(report.S,1i*w))-halfPower,[0.1 0.2]);
report.wAtPointSeven = fzero(@(w) abs(evalfr(report.S,1i*w))-0.7,[0.1 0.2]);
report.wThreeDB = bandwidth(report.T);

% A unit step in commanded attitude, from rest.
report.time = (0:0.1:100).';
report.step = step(report.T,report.time);
[peak,index] = max(report.step);
report.peakTime = report.time(index);
report.overshoot = (peak-dcgain(report.T))/dcgain(report.T);
report.slopeFrequencies = [0.1 10];
report.phaseDegrees = -180 + atand(report.slopeFrequencies);

if makeFigures
    folder = fullfile(fileparts(mfilename('fullpath')),'figures');
    if ~isfolder(folder)
        mkdir(folder);
    end
    drawSlopes(folder,report);
    drawWeight(folder);
    drawLoop(folder,G,Dc,report);
    drawClosedLoop(folder,report);
    drawStep(folder,report);
end
end

function f = newFigure(height)
f = figure('Visible','off','Color','white','Position',[100 100 780 height]);
set(f,'DefaultAxesFontSize',12,'DefaultLineLineWidth',2);
end

function saveFigure(f,folder,name)
base = fullfile(folder,['n07_' name]);
exportgraphics(f,[base '.svg'],'ContentType','vector','BackgroundColor','white');
exportgraphics(f,[base '.png'],'Resolution',150,'BackgroundColor','white');
close(f);
end

function drawSlopes(folder,r)
f = newFigure(565);
tiledlayout(f,2,1,'TileSpacing','compact');
w = logspace(-2,2,901);
nexttile;
semilogx(w,20*log10(hypot(1,w)./w.^2));
hold on; grid on;
semilogx(w,20*log10(max(1,w)./w.^2),'--');
text(0.025,19,'n = -2  (-40 dB/decade)');
text(3.4,0,'n = -1  (-20 dB/decade)');
ylabel('Magnitude (dB)');
title('A zero at 1 rad/s changes the slope of a double integrator');
legend('Exact magnitude','Straight-line sketch','Location','northeast');
nexttile;
n = -2 + w.^2./(1+w.^2);
semilogx(w,-180+atand(w)); hold on; grid on;
semilogx(w,90*n,'--');
plot(r.slopeFrequencies,r.phaseDegrees,'ko','MarkerFaceColor','white');
plot(r.slopeFrequencies,[-180 -90],'ks','MarkerFaceColor','white');
xlabel('Frequency (rad/s)'); ylabel('Phase (deg)');
ylim([-190 -80]); yticks(-180:30:-90);
legend('Exact phase','90n from local slope','Exact at 0.1 and 10','From sketch slopes', ...
    'Location','southeast','NumColumns',2);
saveFigure(f,folder,'gain_phase_slopes');
end

function drawWeight(folder)
f = newFigure(365);
u = logspace(-5,log10(6),801);
weight = log1p(exp(-u))-log(-expm1(-u));
plot(-u,weight,'Color',[0 0.36 0.60]); hold on;
plot(u,weight,'Color',[0 0.36 0.60]); grid on;
xline(0,':'); xlim([-6 6]); ylim([0 5]);
text(0.17,4.45,'Unbounded at u = 0');
xlabel('Log frequency ratio, u = ln(\omega/\omega_0)'); ylabel('Weight W(u)');
title('Slopes on both sides of the evaluation frequency contribute');
saveFigure(f,folder,'weighting_function');
end

function drawLoop(folder,G,Dc,r)
f = newFigure(405);
w = logspace(-2,0.3,901);
plant = semilogx(w,20*log10(abs(squeeze(freqresp(G,w)))),'-.'); hold on; grid on;
withZero = semilogx(w,20*log10(abs(squeeze(freqresp(Dc*G,w)))),'--');
full = semilogx(w,20*log10(abs(squeeze(freqresp(r.L,w)))),'Color',[0.06 0.43 0.32]);
yline(0,':'); xline(r.zeroBreak,':'); xline(r.target,':');
plot(r.wc,0,'ko','MarkerFaceColor','white');
text(r.zeroBreak*1.06,74,'Zero break  0.05');
text(r.target*1.09,60,'Target  0.20');
xlabel('Frequency (rad/s)'); ylabel('Magnitude (dB)');
title('Shape the curve with the PD zero, then shift it down by 40 dB');
legend([plant withZero full],{'Plant G','With zero  D_cG','With gain  L = KD_cG'}, ...
    'Location','southwest');
saveFigure(f,folder,'ex614_loop_shaping');
end

function drawClosedLoop(folder,r)
f = newFigure(410);
w = logspace(-2,0,901);
tracking = semilogx(w,abs(squeeze(freqresp(r.T,w)))); hold on; grid on;
sensitivity = semilogx(w,abs(squeeze(freqresp(r.S,w))),'--');
level = 1/sqrt(2);
yline(level,':');
plot(r.wBW,level,'o','Color',tracking.Color,'MarkerFaceColor','white');
plot(r.wDRB,level,'s','Color',sensitivity.Color,'MarkerFaceColor','white');
wcLine = xline(r.wc,'-.');
text(r.wDRB*0.95,level-0.23,sprintf('%.3f',r.wDRB),'HorizontalAlignment','right');
text(r.wBW*1.08,level+0.075,sprintf('%.3f',r.wBW));
text(0.012,level+0.05,'1/\surd2');
xlabel('Frequency (rad/s)'); ylabel('Magnitude (ratio)');
ylim([0 1.3]);
title('Tracking falls and sensitivity rises through the same threshold');
legend([tracking sensitivity wcLine],{'Tracking |T|','Sensitivity |S|', ...
    sprintf('Loop crossover  %.3f rad/s',r.wc)},'Location','southoutside','NumColumns',3);
saveFigure(f,folder,'ex614_closed_loop');
end

function drawStep(folder,r)
f = newFigure(365);
plot(r.time,r.step); hold on; grid on; yline(1,'--');
peak = dcgain(r.T)*(1+r.overshoot);
plot(r.peakTime,peak,'ko','MarkerFaceColor','white');
text(r.peakTime+4,peak+0.045,sprintf('Peak %.4f at %.0f s',peak,r.peakTime));
xlabel('Time (s)'); ylabel('Attitude (unit step command)');
xlim([0 100]); ylim([0 1.3]);
title('The PD zero produces overshoot with two real closed-loop poles');
saveFigure(f,folder,'ex614_step');
end
