function [T_master_data,T_data] = load_demographics_classroom(resultsDir, studyIDs, T_master_data)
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


for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    if ~exist(studyFolder, 'dir')
        warning('Folder for study %s not found. Skipping.', studyIDs{s});
        continue;
    end
    
    eventcsvFile = fullfile(studyFolder, 'experiment_events.csv');
    democvFile = fullfile(studyFolder, 'demographics.csv');

    if ~exist(eventcsvFile, 'file')
        warning('CSV file %s not found. Skipping.', eventcsvFile);
        continue;
    end
    
    T_experiment_events = readtable(eventcsvFile);
    T_data = readtable(democvFile);
    
    % ---- Clean: unwrap cells with single strings into plain strings ----
    for v = 1:width(T_data)
        if iscell(T_data.(v)) && all(cellfun(@(x) ischar(x) || isstring(x), T_data.(v)))
            % Convert to string array
            T_data.(v) = string(T_data.(v));
        end
    end

    user_id_completed = T_experiment_events.user_id(T_experiment_events.trials_completed >= 48);


    T_data = T_data(ismember(T_data.user_id, user_id_completed),:);


    T_data = T_data(ismember(T_data.EmplID, T_master_data.EmplID),:);

    T_data = sortrows(T_data, "EmplID");
    T_master_data = sortrows(T_master_data, "EmplID");


    [found, loc] = ismember(T_master_data.EmplID, T_data.EmplID);

    colsToTransfer = ["user_id","study_id", "Age", "Sex"]; 

    for i = 1:numel(colsToTransfer)
        colName = colsToTransfer{i};
        colData = T_data.(colName);
    
        % Initialize new column with NaN or <missing>
        if isnumeric(colData)
            newCol = NaN(height(T_master_data),1);
        elseif isstring(colData) || iscellstr(colData)
            newCol = strings(height(T_master_data),1);
        else
            newCol = repmat(missing, height(T_master_data),1);
        end
    
        % Fill only the matching rows
        newCol(found) = colData(loc(found));
    
        % Attach to T_demographics
        T_master_data.(colName) = newCol;
    end
    
end

end
