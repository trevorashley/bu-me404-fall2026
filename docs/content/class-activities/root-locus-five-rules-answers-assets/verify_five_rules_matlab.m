function verify_five_rules_matlab
%VERIFY_FIVE_RULES_MATLAB Check every model and export private demonstrations.
folder = fileparts(mfilename('fullpath'));
verify_concept_checks
figureFolder = fullfile(folder,'figures');
if ~isfolder(figureFolder)
    mkdir(figureFolder)
end
originalVisibility = get(groot,'DefaultFigureVisible');
cleanup = onCleanup(@() set(groot,'DefaultFigureVisible',originalVisibility));
set(groot,'DefaultFigureVisible','off')
pointChoices = {[-2 -3],[-0.5 -1.5 -1+1i],[-1.5 -4], ...
    [-0.5 -5],[-3 -1.5 -1+1i],[-1 -2 -1+sqrt(3)*1i]};
expectedGains = {[1 2],[0.75 0.75 2],[1.5 1.5], ...
    [21/8 15],[4.5 4.5 2],[5 8 8]};
gainCount = 0;
choiceCount = 0;
for problemNumber = 1:6
    result = five_rules_demo(problemNumber);
    for idx = 1:numel(result.gains)
        gainCount = gainCount+1;
        gain = result.gains(idx);
        locusPoles = rlocus(result.L0,gain);
        expected = result.poles{idx};
        distances = abs(locusPoles(:)-expected(:).');
        assert(all(min(distances,[],1)<1e-5) && all(min(distances,[],2)<1e-5))
        if gain > 0
            feedbackPoles = pole(feedback(gain*result.L0,1));
            distances = abs(feedbackPoles(:)-expected(:).');
            assert(all(min(distances,[],1)<1e-5) && all(min(distances,[],2)<1e-5))
        end
    end
    allPoles = vertcat(result.poles{:});
    plotLimits = axis(result.poleAxes);
    assert(all(real(allPoles)>=plotLimits(1) & real(allPoles)<=plotLimits(2)))
    assert(all(imag(allPoles)>=plotLimits(3) & imag(allPoles)<=plotLimits(4)))
    if problemNumber == 2
        eventIndex = find(abs(result.gains-1)<1e-10,1);
        assert(sum(abs(result.poles{eventIndex}+1)<1e-5)==2)
    elseif problemNumber == 4
        meeting = -2+2*sqrt(3)/3;
        eventIndex = find(abs(result.gains-16*sqrt(3)/9)<1e-10,1);
        assert(sum(abs(result.poles{eventIndex}-meeting)<1e-5)==2)
    elseif problemNumber == 5
        assert(numel(result.poles{1})==2 && all(result.poles{1}==0))
        eventIndex = find(abs(result.gains-4)<1e-10,1);
        assert(sum(abs(result.poles{eventIndex}+2)<1e-5)==2)
    end
    for idx = 1:numel(pointChoices{problemNumber})
        point = pointChoices{problemNumber}(idx);
        gain = expectedGains{problemNumber}(idx);
        loopValue = evalfr(result.L0,point);
        assert(abs(1/abs(loopValue)-gain)<1e-10)
        assert(abs(1+gain*loopValue)<1e-10)
        fullPoles = pole(feedback(gain*result.L0,1));
        assert(numel(fullPoles)==numel(result.A)-1)
        assert(min(abs(fullPoles-point))<1e-8)
        choiceCount = choiceCount+1;
    end
    if problemNumber == 2
        % Magnitude alone would give positive K = 3 at an off-locus point.
        assert(abs(1/abs(evalfr(result.L0,1))-3)<1e-10)
        assert(abs(-1/evalfr(result.L0,1)+3)<1e-10)
    end
    set(result.figure,'Position',[100 100 1400 700])
    exportgraphics(result.figure,fullfile(figureFolder, ...
        sprintf('problem-%d-matlab.pdf',problemNumber)),'ContentType','vector')
    close(result.figure)
    chosen = five_rules_demo(problemNumber,expectedGains{problemNumber}(1));
    assert(isscalar(chosen.gains))
    assert(min(abs(chosen.poles{1}-pointChoices{problemNumber}(1)))<1e-8)
    close(chosen.figure)
    fprintf('Problem %d: all gain checks passed.\n',problemNumber)
end
fprintf('All six demonstrations verified: %d gain sets, %d point choices, and six chosen-gain calls.\n',gainCount,choiceCount)
disp('Existing figures were preserved.')
end
