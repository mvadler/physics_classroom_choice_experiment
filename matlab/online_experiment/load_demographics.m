function T_master_data = load_demographics(resultsDir, studyIDs, conditions, videos, T_master_data)
%LOAD_DEMOGRAPHICS Loads all trial CSVs and labels with metadata
%
% Inputs:
%   resultsDir  - folder with all study folders
%   studyIDs    - cell array of study folder names
%   conditions  - cell array of 'control'/'intervention'
%   videos      - cell array of video names
%
% Output:
%   T_demographics - table with all demographics combined

T_demographics = table();

for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    if ~exist(studyFolder, 'dir')
        warning('Folder for study %s not found. Skipping.', studyIDs{s});
        continue;
    end
    
    csvFile = fullfile(studyFolder, 'demographics.csv');
    if ~exist(csvFile, 'file')
        warning('CSV file %s not found. Skipping.', csvFile);
        continue;
    end
    
    T = readtable(csvFile);

    T.unique_code = str2double(strcat(string(T.user_id), string(T.study_id)));    
    
    T = T(ismember(T.unique_code, T_master_data.unique_code),:);
    
    for v = 1:width(T)
        if iscell(T.(v)) && all(cellfun(@(x) ischar(x) || isstring(x), T.(v)))
            % Convert to string array
            T.(v) = string(T.(v));
        end
    end
    T.condition = repmat(conditions(s), height(T), 1);
    T.video = repmat(videos(s), height(T), 1);

    T_demographics = [T_demographics; T];

    vars = {'Age', 'Device', 'EducationLevelSelection','Glasses', 'Ladder','MajorSelection', 'NativeLanguage', 'Sex'};  % variables from T

    [tf, idx] = ismember(T_master_data.unique_code, T.unique_code);
    
    for k = 1:length(vars)
        T_master_data.(vars{k})(tf) = T.(vars{k})(idx(tf));
    end


end

end
