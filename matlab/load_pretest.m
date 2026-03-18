function T_pretest = load_pretest(resultsDir, studyIDs, conditions, videos, T_master_data)
%LOAD_ALL_TRIALS Loads all trial CSVs and labels with metadata
%
% Inputs:
%   resultsDir  - folder with all study folders
%   studyIDs    - cell array of study folder names
%   conditions  - cell array of 'control'/'intervention'
%   videos      - cell array of video names
%   trialNames  - cell array of trial names (prefix of CSV files)
%
% Output:
%   allData     - table with all trials combined


T_pretest = table();


for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    if ~exist(studyFolder, 'dir')
        warning('Folder for study %s not found. Skipping.', studyIDs{s});
        continue;
    end
    
    csvFile = fullfile(studyFolder, 'Pretest_questions_answers_transposed.csv');
    if ~exist(csvFile, 'file')
        warning('CSV file %s not found. Skipping.', csvFile);
        continue;
    end
    
    T = readtable(csvFile);


    T.unique_code = str2double(strcat(string(T.user_id), string(T.study_id)));    
    
    T = T(ismember(T.unique_code, T_master_data.unique_code),:);


    T.condition = repmat(conditions(s), height(T), 1);
    T.video = repmat(videos(s), height(T), 1);


    T_pretest = [T_pretest; T];
end


end