% Define paths to your 4 experiment folders
%experimentFolders = {'1540', '1541', '1542', '1543'};
%experimentFolders = {'1544', '1545', '1546', '1547'};
%experimentFolders = {'1559', '1560', '1561', '1562'};
experimentFolders = {'1641', '1642', '1643', '1644'};

allAnswers = table();
completedIDs = [];  % Unique composite experiment_user_ids
completionCounts = zeros(1, numel(experimentFolders));

for i = 1:numel(experimentFolders)
    folder = experimentFolders{i};
    experiment_id = str2double(folder);
    
    % Load answers_transpose.csv
    transposeFile = fullfile('../../data/results', folder, 'answers_transposed.csv');
    if isfile(transposeFile)
        answers = readtable(transposeFile);
        answers.experiment_id = repmat(experiment_id, height(answers), 1); % Tag experiment
        answers.composite_id = strcat(string(experiment_id), "_", string(answers.user_id));
        allAnswers = [allAnswers; answers];
    else
        warning('answers_transpose.csv not found in %s', folder);
    end

    % Load experiment_events.csv to check for completion
    eventsFile = fullfile('../../data/results', folder, 'experiment_events.csv');
    if isfile(eventsFile)
        events = readtable(eventsFile);
        if ismember('trials_completed', events.Properties.VariableNames)
            isComplete = events.trials_completed >= 4;
            completedUsers = unique(events.user_id(isComplete));
            completedCompIDs = strcat(string(experiment_id), "_", string(completedUsers));
            completedIDs = [completedIDs; completedCompIDs];
            completionCounts(i) = numel(completedUsers);
        else
            warning('"trials_completed" column not found in %s', folder);
        end
    else
        warning('experiment_events.csv not found in %s', folder);
    end
end

% Keep only completed users
isCompleted = ismember(allAnswers.composite_id, completedIDs);
filteredAnswers = allAnswers(isCompleted, :);

% Mark correct answers (1 = correct, others = incorrect)
isCorrect = filteredAnswers(:,2:end-3) == 1;

% Calculate percentage of correct answers per question
numParticipants = size(isCorrect, 1);
numCorrectPerQuestion = sum(isCorrect, 1);
correctRatePerQuestion = numCorrectPerQuestion.*100 ./ numParticipants;

values = table2array(correctRatePerQuestion);
[sortedValues, sortIdx] = sort(values);
sortedNames = correctRatePerQuestion.Properties.VariableNames(sortIdx);
sortedTable = array2table(sortedValues, 'VariableNames', sortedNames);

N = length(values);
startIdx = floor((N - 10)/2) + 5;
endIdx = startIdx + 9;
middleValues = sortedValues(startIdx:endIdx);
middleNames = sortedNames(startIdx:endIdx);

% Create new table with those 10
best_10_questions = array2table(middleValues, 'VariableNames', middleNames);