function T_master_data = filter_participants_classroom(resultsDir, studyIDs)



for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    if ~exist(studyFolder, 'dir')
        warning('Folder for study %s not found. Skipping.', studyIDs{s});
        continue;
    end
    
    rosterFile = fullfile('../../../data/', '203_all.csv');
    
    csvFile = fullfile(studyFolder, 'demographics.csv');

    T = readtable(csvFile);

    if ~exist(csvFile, 'file')
        warning('Demographics file %s not found. Skipping.', csvFile);
        continue;
    end
    
    T_master_data = readtable(rosterFile);

    T_master_data.Properties.VariableNames{'OrgDefinedID'} = 'EmplID';

    for v = 1:width(T_master_data)
        if iscell(T_master_data.(v)) && all(cellfun(@(x) ischar(x) || isstring(x), T_master_data.(v)))
            % Convert to string array
            T_master_data.(v) = string(T_master_data.(v));
        end
    end


end


end