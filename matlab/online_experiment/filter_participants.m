function T_master_data = filter_participants(resultsDir, studyIDs)

T_master_data = table();


for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    if ~exist(studyFolder, 'dir')
        warning('Folder for study %s not found. Skipping.', studyIDs{s});
        continue;
    end
    
    csvFile = fullfile(studyFolder, 'experiment_events.csv');
    if ~exist(csvFile, 'file')
        warning('CSV file %s not found. Skipping.', csvFile);
        continue;
    end
    
    T = readtable(csvFile);
    T.study_id = repmat(str2double(studyIDs{s}), size(T,1), 1);


    T = T(T.trials_completed > 50 & ~strcmp(T.PROLIFIC_PID,'630d15ad65adb636333c2a00'),{'user_id','fs_mean_landmark_timeseries','study_id'});
    T.unique_code = str2double(strcat(string(T.user_id), string(T.study_id)));
    
    T_master_data = [T_master_data; T];
end


end