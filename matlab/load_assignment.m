function [T_master_data, T_answers] = load_assignment(resultsDir, studyIDs, T_master_data,assignment_number)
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

T_answers_Assignment = table();
for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    answers_csvFile = fullfile(studyFolder, 'Posttest_Questions_answers_transposed.csv');
    demographics_csvFile = fullfile(studyFolder, 'data_points.csv');
    
    warning off
    T_answers = readtable(answers_csvFile);
    T_demographics = readtable(demographics_csvFile);
    warning on
    T_demographics = T_demographics(strcmp(T_demographics.kind,"Freetext"),:);
    users = unique(T_demographics.user_id);
    T_demo = table();
    for iUser = 1:length(users)
        T = sortrows(T_demographics(T_demographics.user_id == users(iUser),:),'datetime');
        T.value = cellfun(@(x) ...
            regexp(x, '\d+', 'match', 'once'), ...
            T.value, 'UniformOutput', false);
        T_demo = [T_demo; T(end,:)];
    end

    % keep only the ones with answers
    [~, idxT] = ismember(T_answers.user_id, T_demo.user_id);
    T_demo = T_demo(idxT,:);
    T_answers.EmplID = T_demo.value;

    % get the number of correct answer
    vals = T_answers{:,2:12};   % curly braces → extract numeric values
    % Create logical matrix: true where value == 1
    correctLogical = (vals == 1);
    % Convert logicals to double (1s and 0s)
    correct = double(correctLogical);
    T_answers.total_correct = sum(correct,2);

    T_answers.EmplID = str2double(string(T_answers.EmplID));
    
    [isMatch, idxT] = ismember(T_master_data.EmplID, T_answers.EmplID);
    % Fill in only for matched rows
    colName = sprintf('Assignment%d_answers', assignment_number);
    T_master_data.(colName)(isMatch) = T_answers.total_correct(idxT(isMatch));

    vidNumName = sprintf('Assignment%d_video', assignment_number);
    videoNum = mod(s-1, 3) + 1;
    T_master_data.(vidNumName)(isMatch) = videoNum * ones(sum(isMatch),1);

    T_answers_Assignment = [T_answers_Assignment; T_answers];
    
end

end