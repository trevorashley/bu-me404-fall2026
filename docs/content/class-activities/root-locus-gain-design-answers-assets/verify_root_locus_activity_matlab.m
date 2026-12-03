function verify_root_locus_activity_matlab
%VERIFY_ROOT_LOCUS_ACTIVITY_MATLAB Run every activity check and save private plots.
% Requires Control System Toolbox; run this function from its containing folder.
assetFolder = fileparts(mfilename('fullpath'));
helperFolder = fileparts(assetFolder);
figureFolder = fullfile(assetFolder,'figures');
if ~isfolder(figureFolder)
    mkdir(figureFolder)
end
originalPath = path;
originalVisibility = get(groot,'DefaultFigureVisible');
cleanupSettings = onCleanup(@() restoreSettings(originalPath,originalVisibility));
addpath(helperFolder)
set(groot,'DefaultFigureVisible','off')
roundGains = [1 NaN NaN 25/4 1 224/27];
for roundNumber = 1:6
    existingFigures = findall(groot,'Type','figure');
    if isnan(roundGains(roundNumber))
        result = root_locus_check(roundNumber);
    else
        result = root_locus_check(roundNumber,roundGains(roundNumber));
    end
    switch roundNumber
        case 1
            assert(abs(result.comparison.Overshoot_percent(1)-29.8436) < 0.001)
        case 3
            assert(all(real(result.poles{1,1}) < 0))
            assert(all(real(result.poles{1,2}) < 0))
            assert(all(real(result.poles{2,1}) < 0))
            assert(any(real(result.poles{2,2}) > 0))
        case 4
            exactRoots = [-1+1i*sqrt(3/2); -1-1i*sqrt(3/2)];
            distances = min(abs(result.poles-exactRoots.'),[],2);
            assert(all(distances < 1e-5))
            otherEvent = pole(feedback(4*result.L0,1));
            assert(sum(abs(otherEvent+1) < 1e-5) == 2)
        case 5
            assert(abs(result.comparison.SettlingTime_1percent_s(1)-8.7806) < 0.002)
        case 6
            assert(abs(result.comparison.Overshoot_percent(1)-15.5373) < 0.001)
            assert(abs(result.comparison.SettlingTime_1percent_s(1)-6.8025) < 0.002)
            assert(abs(result.Kv-28/27) < 1e-10)
            disp('Accuracy-bound K = 40 poles:')
            disp(pole(feedback(40*result.L0,1)))
    end
    newFigures = setdiff(findall(groot,'Type','figure'),existingFigures);
    [~,order] = sort([newFigures.Number]);
    newFigures = newFigures(order);
    for idx = 1:numel(newFigures)
        fig = newFigures(idx);
        set(fig,'Position',[100 100 1400 800],'Color','white')
        exportgraphics(fig,fullfile(figureFolder, ...
            sprintf('round-%d-%d.png',roundNumber,idx)),'Resolution',130);
    end
    close(newFigures)
    fprintf('Round %d passed.\n',roundNumber)
end
% A stable accuracy-bound design outlasts the default horizon. Do not return
% apparently verified metrics from that truncated response; a longer run works.
existingFigures = findall(groot,'Type','figure');
shortRun = root_locus_check(6,40);
assert(all(isnan(shortRun.comparison{:,:}),'all'))
longRun = root_locus_check(6,40,120);
assert(all(isfinite(longRun.comparison{:,:}),'all'))
assert(all(longRun.comparison.SettlingTime_1percent_s > 30))
assert(all(longRun.comparison.SettlingTime_1percent_s < 120))
close(setdiff(findall(groot,'Type','figure'),existingFigures))
fprintf('All MATLAB checks passed, including short/extended horizons; plots saved in %s.\n',figureFolder)
end

function restoreSettings(originalPath,originalVisibility)
path(originalPath)
set(groot,'DefaultFigureVisible',originalVisibility)
end
