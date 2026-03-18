function T_cog = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data)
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
T_cog = table();
for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    if ~exist(studyFolder, 'dir')
        warning('Folder for study %s not found. Skipping.', studyIDs{s});
        continue;
    end
    
    csvFile = fullfile(studyFolder, 'Cognitive_Load_Questionnaire_answers_transposed.csv');
    userCsvFile = fullfile(studyFolder, 'answers.csv');
    if ~exist(csvFile, 'file')
        warning('CSV file %s not found. Skipping.', csvFile);
        continue;
    end
    
    T = readtable(csvFile);
    T_user = readtable(userCsvFile);
    T.EMPLID = str2double(arrayfun(@(u) getEmplID(u, T_user), T.user_id));

    T = T(ismember(T.EMPLID, T_master_data.EmplID),:);

    T_cog = [T_cog; T];

end

end
