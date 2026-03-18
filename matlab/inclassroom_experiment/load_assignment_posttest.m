function [T_master_data, T_answers] = load_assignment_posttest(resultsDir, studyIDs, T_master_data)
%LOAD_ASSIGNMENT_POSTTEST Loads posttest answers and maps them to master data
%
% T_answers keeps ALL rows (even unfinished forms)

studyFolder = fullfile(resultsDir, studyIDs{1});

answers_csvFile      = fullfile(studyFolder, 'Pretest_Questions_answers_transposed.csv');
demographics_csvFile = fullfile(studyFolder, 'demographics.csv');

warning off
T_answers       = readtable(answers_csvFile);
T_demographics  = readtable(demographics_csvFile);
warning on

%  Compute total correct
vals = T_answers{:,2:17};          % numeric answers
correctLogical = (vals == 1);
correct = double(correctLogical);

% If someone never answered anything, sum = 0
T_answers.total_correct = sum(correct, 2, 'omitnan');

% Map EmplID from demographics WITHOUT removing rows
[isDemoMatch, idxDemo] = ismember(T_answers.user_id, T_demographics.user_id);

% Initialize EmplID column
T_answers.EmplID = nan(height(T_answers),1);

% Fill only matched rows
T_answers.EmplID(isDemoMatch) = ...
    str2double(string(T_demographics.EmplID(idxDemo(isDemoMatch))));

% Map posttest scores into master table 
[isMatch, idxAns] = ismember(T_master_data.EmplID, T_answers.EmplID);

T_master_data.postTestScore = nan(height(T_master_data),1);
T_master_data.postTestScore(isMatch) = T_answers.total_correct(idxAns(isMatch));

end
