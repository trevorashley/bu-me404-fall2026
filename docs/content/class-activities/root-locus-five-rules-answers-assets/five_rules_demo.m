function result = five_rules_demo(problemNumber,selectedGain)
%FIVE_RULES_DEMO Instructor demonstration after construction and gain selection.
%   R = FIVE_RULES_DEMO(N) plots the full locus and selected pole sets.
%   R = FIVE_RULES_DEMO(N,K) shows all poles at the students' chosen gain K.
%   Requires Control System Toolbox. K = 0 uses the full polynomial.
arguments
    problemNumber (1,1) double {mustBeInteger,mustBeGreaterThanOrEqual(problemNumber,1),mustBeLessThanOrEqual(problemNumber,6)}
    selectedGain (1,1) double {mustBeReal,mustBeFinite,mustBePositive} = 1
end
denominators = {[1 1],[1 2 0],[1 4 3],[1 6 8 0],[1 0 0],[1 4 8 0]};
numerators = {1,1,[1 2],1,[1 1],1};
gainSets = {[0 1 2 3],[0 0.5 0.75 1 2 5],[0 1 1.5 3 10], ...
    [0 1 21/8 16*sqrt(3)/9 10 15],[0 0.5 1 2 4 4.5 8],[0 1 5 8 10 30]};
limits = {[-5 1 -2 2],[-4 2 -3 3],[-6 1 -2 2], ...
    [-7 2 -4 4],[-4 2 -3 3],[-6 2 -4 4]};
result.A = denominators{problemNumber};
result.B = numerators{problemNumber};
result.L0 = tf(result.B,result.A);
result.gains = gainSets{problemNumber};
if nargin == 2
    result.gains = selectedGain;
end
result.poles = cell(size(result.gains));
result.figure = figure('Name',sprintf('Five rules: Problem %d',problemNumber),'Color','white');
tiledlayout(1,2)
nexttile
rlocus(result.L0); grid on; axis equal
axis(limits{problemNumber})
title(sprintf('Problem %d: complete root locus',problemNumber))
result.poleAxes = nexttile; hold on; grid on; axis equal
colors = lines(numel(result.gains));
for idx = 1:numel(result.gains)
    gain = result.gains(idx);
    paddedB = [zeros(1,numel(result.A)-numel(result.B)) result.B];
    % Preserve the starting modes even at K = 0.
    result.poles{idx} = roots(result.A+gain*paddedB);
    plot(real(result.poles{idx}),imag(result.poles{idx}),'s', ...
        'Color',colors(idx,:),'LineWidth',1.6,'MarkerSize',8, ...
        'DisplayName',sprintf('K = %.5g',gain))
    fprintf('Problem %d, K = %.8g; all closed-loop poles:\n',problemNumber,gain)
    disp(result.poles{idx})
end
xline(0,'Color',[0.6 0.6 0.6],'HandleVisibility','off')
yline(0,'Color',[0.6 0.6 0.6],'HandleVisibility','off')
axis(limits{problemNumber})
% Keep every pole visible for both a chosen gain and the default gain sets.
allPoles = vertcat(result.poles{:});
viewLimits = limits{problemNumber};
viewLimits(1) = min(viewLimits(1),min(real(allPoles))-1);
viewLimits(2) = max(viewLimits(2),max(real(allPoles))+1);
viewLimits(3) = min(viewLimits(3),min(imag(allPoles))-1);
viewLimits(4) = max(viewLimits(4),max(imag(allPoles))+1);
axis(viewLimits)
xlabel('Real part of s (s^{-1})'); ylabel('Imaginary part of s (s^{-1})')
if nargin == 2
    title(sprintf('All %d poles at the chosen K = %.5g',numel(result.A)-1,selectedGain))
else
    title('One full set of poles for each fixed gain')
end
legend('Location','best')
end
