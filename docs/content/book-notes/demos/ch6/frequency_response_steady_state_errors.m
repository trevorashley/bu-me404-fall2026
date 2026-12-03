function report = frequency_response_steady_state_errors(makeFigures)
%FREQUENCY_RESPONSE_STEADY_STATE_ERRORS Type 0 step and Type 1 ramp tracking.
% Requires MATLAB and Control System Toolbox. FALSE computes without figures.
if nargin < 1, makeFigures = true; end
s = tf('s');
L = 10/(s*(s+1)); T = feedback(L,1); S = feedback(1,L);
report.poles = pole(T);
assert(all(real(report.poles)<0),'Closed loop must be stable.');
report.Kv = dcgain(minreal(s*L)); % Algebraic evaluation of lim(s*L), not hardware cancellation.
report.stepError = dcgain(S);
report.rampError = 1/report.Kv;
report.readingFrequency = [.01 1];
report.asymptoteReadings = 10./report.readingFrequency;
report.exactReadings = abs(squeeze(freqresp(L,report.readingFrequency))).';
report.time = (0:.002:30)';
report.reference = report.time;
report.error = lsim(S,report.reference,report.time);
wd = sqrt(39)/2; t = report.time;
report.exactError = .1+exp(-t/2).*(-.1*cos(wd*t)+.95/wd*sin(wd*t));
report.maxTransientDifference = max(abs(report.error-report.exactError));
report.finalError = report.error(end);
report.finalTransientBound = exp(-t(end)/2)*hypot(.1,.95/wd);
if ~makeFigures, return; end
out = fullfile(fileparts(mfilename('fullpath')),'figures');
if ~isfolder(out), mkdir(out); end
% Feedback diagram: unity return enters the lower minus port.
f = figure('Color','w','Position',[100 100 1000 350]);
axes('Position',[0 0 1 1]); axis([0 10 0 3.5]); axis off; hold on
rectangle('Position',[4.3 1.65 2 1.1],'LineWidth',1.5);
text(5.3,2.2,'L(s) = D_c(s)G(s)','HorizontalAlignment','center','FontSize',15);
th = linspace(0,2*pi,160);plot(2.6+.24*cos(th),2.2+.24*sin(th),'k','LineWidth',1.4);
arrow([.7 2.2],[2.34 2.2]); arrow([2.85 2.2],[4.3 2.2]); arrow([6.3 2.2],[9.2 2.2]);
plot([8 8 2.6],[2.2 .65 .65],'k','LineWidth',1.5);arrow([2.6 .65],[2.6 1.94]);
plot(8,2.2,'k.','MarkerSize',18);
text(.8,2.55,'R(s)','FontSize',15);text(3.35,2.55,'E(s)','FontSize',15);text(8.6,2.55,'Y(s)','FontSize',15);
text(2.05,2.45,'+','FontSize',18);text(2.95,1.8,'-','FontSize',22);
text(4.5,.3,'Unity sensor: H(s) = 1','FontSize',14);
saveplot(f,out,'n03_error_feedback');
% Symbolic sketch, with arbitrary plot coordinates and no invented gain.
f = figure('Color','w','Position',[100 100 960 400]);
axes('Position',[.1 .2 .52 .65]);semilogx([.01 1],[1 1],'LineWidth',2);hold on;grid on
xlim([.01 10]);ylim([0 1.8]);yticks(1);yticklabels({'K_p'});xticks([.01 .1 1 10]);xticklabels({});
xlabel('Frequency (log scale)');ylabel('Linear magnitude');title('Type 0: low-frequency asymptote');
text(.025,1.2,'Horizontal: 0 dB/decade','FontSize',13);
annotation(f,'textbox',[.68 .38 .3 .22],'String',{'Unit-step error:','e_{ss} = 1/(1+K_p)'},'EdgeColor','none','FontSize',15);
saveplot(f,out,'n03_type0_asymptote');
plot_type0_step_example(out);
plot_type1_ramp_example(out);
w = logspace(-2,1,1400);
f = figure('Color','w','Position',[100 100 1000 580]);
loglog(w,10./(w.*sqrt(1+w.^2)),'LineWidth',1.8);hold on
loglog(w,10./w,'--','LineWidth',1.8);
loglog([.01 1],[1000 10],'ko','MarkerFaceColor','w','MarkerSize',8);
loglog(1,10/sqrt(2),'s','MarkerFaceColor',[0 .45 .74],'MarkerSize',8);
grid on;xlim([.008 12]);ylim([.05 2000]);xlabel('Frequency (rad/s)');ylabel('Linear loop magnitude');
title('Example 6.7: model from FPE Fig. 6.13');
legend('Exact 10/[omega sqrt(1+omega^2)]','Extended low-frequency line 10/omega','Asymptote readings','Exact at 1 rad/s','Location','southwest');
text(.014,1100,'A(0.01) = 1000','FontSize',12);
text(1.3,15,'A(1) = 10','FontSize',12);
text(.18,3.5,'M(1) = 7.07107','FontSize',12);
saveplot(f,out,'n03_ex607_asymptote');
f = figure('Color','w','Position',[100 100 1000 460]);
plot(t,report.exactError,'LineWidth',1.8);hold on
plot(t(1:250:end),report.error(1:250:end),'o','MarkerSize',4);
yline(.1,'--','LineWidth',1.3);grid on;xlabel('Time (s)');ylabel('Tracking error (output units)');xlim([0 30]);
title('Example 6.7: unit-ramp error');legend('Exact transient','MATLAB lsim samples','Steady-state error 0.1','Location','northeast');
saveplot(f,out,'n03_ex607_ramp_error');
end
function plot_type0_step_example(out)
Dc = 5;
G = tf(3,[1 2]);
L = Dc*G;
T = feedback(L,1);
S = feedback(1,L);
Kp = dcgain(L);
plateauDB = 20*log10(Kp);
w = logspace(-2,3,900);
loop = squeeze(freqresp(L,w));
blue = [0.08 0.33 0.52];
rust = [0.65 0.22 0.07];

% Mark the reading on the low-frequency asymptote, to the left of the pole.
f = figure('Color','w','Position',[100 100 820 470]);
tiledlayout(2,1,'TileSpacing','compact','Padding','compact');
nexttile;
semilogx(w,20*log10(abs(loop)),'Color',blue,'LineWidth',2); hold on
semilogx([w(1) 2],[plateauDB plateauDB],'k--','LineWidth',1.1);
semilogx(.05,plateauDB,'ko','MarkerFaceColor','w','MarkerSize',6);
text(.05,plateauDB-5,sprintf('  %.1f dB',plateauDB),'VerticalAlignment','top','FontSize',13);
xline(2,':','2 rad/s','LabelOrientation','horizontal','LabelVerticalAlignment','bottom');
xlim(w([1 end])); ylim([-40 25]); grid on; ylabel('Magnitude (dB)'); set(gca,'FontSize',13);
nexttile;
semilogx(w,angle(loop)*180/pi,'Color',blue,'LineWidth',2); hold on
xline(2,':'); xlim(w([1 end])); ylim([-95 5]); yticks([-90 -45 0]); grid on
ylabel('Phase (deg)'); xlabel('Frequency (rad/s)'); set(gca,'FontSize',13);
saveplot(f,out,'n03_type0_loop_bode');

plot_closed_loop_bode(out,'n03_type0_closed_loop_bode',T,S,w,[-40 5],[-95 65]);

t = linspace(0,.5,600);
f = figure('Color','w','Position',[100 100 920 315]);
plot(t,ones(size(t)),'k:','LineWidth',1.8); hold on
plot(t,step(T,t),'-','Color',blue,'LineWidth',2);
plot(t,step(S,t),'--','Color',rust,'LineWidth',2);
% Cap the bracket at the final output and reference levels.
outputFinal = dcgain(T);
bracketTime = .36;
plot(bracketTime*[1 1],[outputFinal 1],'k-','LineWidth',1.3);
for level = [outputFinal 1]
    plot(bracketTime+[-.004 .004],[level level],'k-','LineWidth',1.3);
end
text(bracketTime+.009,(1+outputFinal)/2,'e_{ss} = 2/17','FontSize',15);
xlim(t([1 end])); ylim([-.03 1.07]); grid on; xlabel('Time (s)'); ylabel('Amplitude');
legend('r(t)  reference','y(t)  output','e(t)  error','Location','east');
set(gca,'FontSize',14);
saveplot(f,out,'n03_type0_step');
end
function plot_type1_ramp_example(out)
s = tf('s');
Dc = 10/s;
G = 2/(s+10);
L = Dc*G;
T = feedback(L,1);
S = feedback(1,L);
Kv = dcgain(minreal(s*L));  % Evaluate the limit of s*L(s) at the origin.
blue = [0.08 0.33 0.52];
rust = [0.65 0.22 0.07];
w = logspace(-2,2,900);
loop = squeeze(freqresp(L,w));
f = figure('Color','w','Position',[100 100 820 475]);
tiledlayout(2,1,'TileSpacing','compact','Padding','compact');
nexttile;
semilogx(w,20*log10(abs(loop)),'-','Color',blue,'LineWidth',2); hold on
semilogx(w,20*log10(Kv./w),'--','Color',rust,'LineWidth',1.8);
readAt = [.1 1];
readingDB = 20*log10(Kv./readAt);
semilogx([readAt 1],[readingDB(1) readingDB],'k:','LineWidth',1.2);
semilogx(readAt,readingDB,'ko','MarkerFaceColor','w','MarkerSize',6);
text(.1,readingDB(1)+3,'26 dB','HorizontalAlignment','center','VerticalAlignment','bottom','FontSize',13);
text(1.2,readingDB(1)-4,'20 dB drop','FontSize',13);
text(.90,readingDB(2)-3,'6 dB','HorizontalAlignment','right','VerticalAlignment','top','FontSize',13);
xline(10,':','10 rad/s','LabelOrientation','horizontal','LabelVerticalAlignment','bottom');
grid on; xlim(w([1 end])); ylim([-60 50]); ylabel('Magnitude (dB)');
legend('Loop magnitude','Initial asymptote','Location','southwest'); set(gca,'FontSize',13);
nexttile;
semilogx(w,angle(loop)*180/pi,'Color',blue,'LineWidth',2); hold on
xline(10,':'); xlim(w([1 end])); ylim([-185 -85]); yticks([-180 -135 -90]);
grid on; ylabel('Phase (deg)'); xlabel('Frequency (rad/s)'); set(gca,'FontSize',13);
saveplot(f,out,'n03_type1_loop_bode');

plot_closed_loop_bode(out,'n03_type1_closed_loop_bode',T,S,logspace(-1,2,700),[-60 6],[-185 95]);

t = (0:.005:4)';
r = t;
y = lsim(T,r,t);
e = lsim(S,r,t);
f = figure('Color','w','Position',[100 100 920 325]);
tiledlayout(1,2,'TileSpacing','compact','Padding','compact');
nexttile;
plot(t,r,'k:','LineWidth',1.8); hold on
plot(t,y,'-','Color',blue,'LineWidth',2);
plot([4 4],[y(end) r(end)],'k-','LineWidth',1.3);
plot(4*[1 1],[y(end) r(end)],'k+','MarkerSize',7);
text(4.09,(r(end)+y(end))/2,sprintf('%.2f',e(end)),'FontSize',14);
grid on; xlim([0 4.7]); xticks(0:4); ylim([0 4.3]); ylabel('Amplitude'); xlabel('Time (s)');
legend('r(t)  reference','y(t)  output','Location','northwest'); set(gca,'FontSize',14);
nexttile;
plot(t,e,'--','Color',rust,'LineWidth',2); hold on
yline(1/Kv,'k:','LineWidth',1.6);
grid on; xlim(t([1 end])); ylim([0 .58]); ylabel('Tracking error'); xlabel('Time (s)');
legend('e(t) = r(t) - y(t)','Prediction  1/K_v','Location','southeast'); set(gca,'FontSize',14);
saveplot(f,out,'n03_type1_ramp');
end
function plot_closed_loop_bode(out,name,T,S,w,magLimits,phaseLimits)
blue = [0.08 0.33 0.52];
rust = [0.65 0.22 0.07];
output = squeeze(freqresp(T,w));
trackingError = squeeze(freqresp(S,w));
f = figure('Color','w','Position',[100 100 920 300]);
tiledlayout(1,2,'TileSpacing','compact','Padding','compact');
nexttile;
semilogx(w,20*log10(abs(output)),'-','Color',blue,'LineWidth',2); hold on
semilogx(w,20*log10(abs(trackingError)),'--','Color',rust,'LineWidth',2);
grid on; xlim(w([1 end])); ylim(magLimits); ylabel('Magnitude (dB)'); xlabel('Frequency (rad/s)');
legend('T (output)','S (error)','Location','southwest'); set(gca,'FontSize',14);
nexttile;
semilogx(w,angle(output)*180/pi,'-','Color',blue,'LineWidth',2); hold on
semilogx(w,angle(trackingError)*180/pi,'--','Color',rust,'LineWidth',2);
grid on; xlim(w([1 end])); ylim(phaseLimits);
yticks(45*ceil(phaseLimits(1)/45):45:phaseLimits(2));
ylabel('Phase (deg)'); xlabel('Frequency (rad/s)'); set(gca,'FontSize',14);
saveplot(f,out,name);
end
function arrow(a,b)
quiver(a(1),a(2),b(1)-a(1),b(2)-a(2),0,'k','LineWidth',1.5,'MaxHeadSize',.15);
end
function saveplot(fig,out,name)
exportgraphics(fig,fullfile(out,[name '.svg']),'ContentType','vector');
exportgraphics(fig,fullfile(out,[name '.png']),'Resolution',160);
close(fig);
end
