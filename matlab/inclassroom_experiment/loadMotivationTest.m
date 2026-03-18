function [T_motivation] = loadMotivationTest(dataPath)

    folderList = dir(fullfile([dataPath, '/Motivation_test/'], 'study_id_*'));
    [~, idx] = max(cellfun(@(x) str2double(regexp(x, '\d+$', 'match', 'once')), {folderList.name}));
    maxStudyFolder = folderList(idx).name;

    motivationFile = [dataPath, 'Motivation_test/', maxStudyFolder, '/datapoints.csv'];

    %demographics
    warning off;
    T_motivation = readtable(motivationFile);
    warning on;
    [~,idx] = sort(T_motivation.user_id); T_motivation = T_motivation(idx,:);