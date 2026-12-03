function verify_concept_checks
%VERIFY_CONCEPT_CHECKS Check the snapshot, retrieval, and P/PD review examples.
gains = [0 0.75 1 2];
expected = {[0;-2],[-0.5;-1.5],[-1;-1],[-1+1i;-1-1i]};
loop = tf(1,[1 2 0]);
for idx = 1:numel(gains)
    actual = rlocus(loop,gains(idx));
    distances = abs(actual(:)-expected{idx}(:).');
    assert(all(min(distances,[],1)<1e-8) && all(min(distances,[],2)<1e-8))
end
assert(polyval([1 2 3],1)==6)
retrievalPoles = pole(feedback(4*tf(1,[1 4 0]),1));
assert(numel(retrievalPoles)==2 && all(abs(retrievalPoles+2)<1e-7))
proportionalPoles = pole(feedback(2*tf(1,[1 0 0]),1));
pdPoles = pole(feedback(2*tf([1 1],[1 0 0]),1));
assert(all(abs(real(proportionalPoles))<1e-8))
assert(all(abs(abs(imag(proportionalPoles))-sqrt(2))<1e-8))
assert(all(abs(real(pdPoles)+1)<1e-8) && all(abs(abs(imag(pdPoles))-1)<1e-8))
disp('Concept checks passed: four snapshots, retrieval, P/PD pole sets, and magnitude counterexample.')
end
