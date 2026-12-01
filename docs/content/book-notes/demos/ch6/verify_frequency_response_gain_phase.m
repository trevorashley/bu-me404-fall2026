function results = verify_frequency_response_gain_phase()
%VERIFY_FREQUENCY_RESPONSE_GAIN_PHASE Check the slope integral and Example 6.14.
r = frequency_response_gain_phase(false);

% Integrate the two open halves separately. With |u| = v^2, the product
% 2v W(v^2) tends to zero even though W itself diverges at the origin.
unitSlope = @(u) ones(size(u));
results.weightArea = weightedIntegral(unitSlope);
assert(abs(results.weightArea-pi^2/2) < 1e-10);
wTest = [0.1 0.4 1 2.5 10];
results.weightedPhase = zeros(size(wTest));
for k = 1:numel(wTest)
    % w^2/(1+w^2) = (1+tanh(ln(w)))/2 avoids overflow on infinite tails.
    slope = @(u) -2 + (1+tanh(log(wTest(k))+u))/2;
    results.weightedPhase(k) = rad2deg(weightedIntegral(slope)/pi);
end
exactPhase = -180 + atand(wTest);
assert(max(abs(results.weightedPhase-exactPhase)) < 1e-8);
assert(max(abs(r.phaseDegrees-exactPhase([1 end]))) < 1e-10);

% Rebuild the model from the published coefficients. Solve the two
% quadratics in x = w^2 by their positive roots.
L = tf([0.2 0.01],[1 0 0]);
T = tf([0.2 0.01],[1 0.2 0.01]);
S = tf([1 0 0],[1 0.2 0.01]);
wc = sqrt((0.04+sqrt(0.04^2+0.0004))/2);
wBW = sqrt((0.06+sqrt(0.06^2+0.0004))/2);
wDRB = 0.1*sqrt(1+sqrt(2));
pm = atand(20*wc);
tight = 1e-10;
assert(abs(r.K-0.01) < tight && abs(r.TD-20) < tight);
assert(abs(r.sketchMagnitude-100) < tight && abs(r.exactMagnitude-sqrt(17)/0.04) < tight);
assert(max(abs([r.wc-wc r.wBW-wBW r.wDRB-wDRB r.pm-pm])) < tight);
assert(abs(abs(evalfr(L,1i*wc))-1) < tight);
assert(abs(180+rad2deg(angle(evalfr(L,1i*wc)))-pm) < tight);
assert(abs(abs(evalfr(T,1i*wBW))/dcgain(T)-1/sqrt(2)) < tight);
assert(abs(abs(evalfr(S,1i*wDRB))-1/sqrt(2)) < tight);
assert(abs(abs(evalfr(S,1i*r.wAtPointSeven))-0.7) < tight);
assert(abs(r.wAtPointSeven-0.1*sqrt(7/3)) < tight);
assert(abs(r.wThreeDB/0.247852038-1) < 0.001);
assert(abs(bandwidth(T,-10*log10(2))/wBW-1) < 0.001);

[gm,marginPM,~,marginWc] = margin(L);
margins = allmargin(L);
assert(isinf(gm) && isinf(r.gm) && margins.Stable);
assert(all(isinf(margins.GainMargin)));
assert(isscalar(margins.PMFrequency) && isscalar(margins.PhaseMargin));
readings = [marginWc margins.PMFrequency];
angles = [marginPM margins.PhaseMargin];
toolboxLoop = arrayfun(@(w) evalfr(L,1i*w),readings);
assert(max(abs(abs(toolboxLoop)-1)) < 0.001);
assert(max(abs(angles-(180+rad2deg(angle(toolboxLoop))))) < 0.01);
assert(max(abs(readings/wc-1)) < 0.001 && max(abs(angles-pm)) < 0.01);

% Numerator coefficients add to the common denominator identically.
[numT,denT] = tfdata(r.T,'v');
[numS,denS] = tfdata(r.S,'v');
assert(max(abs(denT-denS)) < tight);
assert(max(abs(numT+numS-denT)) < tight);
assert(numel(r.poles)==2 && max(abs(r.poles+0.1)) < 1e-8);
assert(abs(dcgain(r.T)-1) < tight && abs(dcgain(r.S)) < tight);
assert(max(abs(squeeze(freqresp(r.T-T,wTest)))) < tight);
assert(max(abs(squeeze(freqresp(r.S-S,wTest)))) < tight);

results.stepMaxError = max(abs(r.step-(1+(0.1*r.time-1).*exp(-0.1*r.time))));
assert(results.stepMaxError < 1e-10);
assert(abs(r.peakTime-20) < tight && abs(r.overshoot-exp(-2)) < tight);
results.crossover = wc;
results.phaseMargin = pm;
results.trackingBandwidth = wBW;
results.rejectionBandwidth = wDRB;
results.passed = true;
end

function value = weightedIntegral(slope)
left = integral(@(v) scaledWeight(v,-1,slope),0,Inf,'AbsTol',1e-12,'RelTol',1e-12);
right = integral(@(v) scaledWeight(v,1,slope),0,Inf,'AbsTol',1e-12,'RelTol',1e-12);
value = left+right;
end

function integrand = scaledWeight(v,side,slope)
integrand = zeros(size(v));
interior = v>0 & isfinite(v);
a = v(interior).^2;
weight = log1p(exp(-a))-log(-expm1(-a));
integrand(interior) = 2*v(interior).*weight.*slope(side*a);
end
