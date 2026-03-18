function T_master_data = load_consent_form_classroom(resultsDir, studyIDs, T_master_data)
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


for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    if ~exist(studyFolder, 'dir')
        warning('Folder for study %s not found. Skipping.', studyIDs{s});
        continue;
    end
    
    csvFile = fullfile(studyFolder, 'Consent form_answers_transposed.csv');
    if ~exist(csvFile, 'file')
        warning('CSV file %s not found. Skipping.', csvFile);
        continue;
    end
    
    T = readtable(csvFile);
    
    % Get the indices of matches (0 if no match)
    [~, idxT] = ismember(T_master_data.EmplID, T.EmplID);
    
    % Preallocate the new column with NaN or empty
    T_master_data.consented = NaN(height(T_master_data), 1);  % or '' if strings
    
    % Only fill rows that have a match
    matchedRows = idxT > 0;
    T_master_data.consented(matchedRows) = T.Consent_1(idxT(matchedRows));

end

end