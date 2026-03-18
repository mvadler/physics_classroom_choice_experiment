function T_cognitive_data = load_cognitive_data(resultsDir, studyIDs, conditions, videos, T_master_data)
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

T_cognitive_data = table();

for s = 1:length(studyIDs)
    studyFolder = fullfile(resultsDir, studyIDs{s});
    
    if ~exist(studyFolder, 'dir')
        warning('Folder for study %s not found. Skipping.', studyIDs{s});
        continue;
    end
    
    csvFile = fullfile(studyFolder, 'cognitive_load_answers_transposed.csv');
    answer_csvFile = fullfile(studyFolder, 'answers.csv');
    if ~exist(csvFile, 'file')
        warning('CSV file %s not found. Skipping.', csvFile);
        continue;
    end
    
    T = readtable(csvFile);
    T.qid_54 = NaN(height(T),1);
    T.qid_55 = NaN(height(T),1);
    T.qid_56 = NaN(height(T),1);
    T_answers = readtable(answer_csvFile);
    users = unique(T_answers.user_id);
    for iParticipant = 1:length(users)
        extraLikertScale = T_answers(T_answers.user_id == users(iParticipant) & strcmp(T_answers.component_name,"Cognitive_Load_Question"),:);
        if size(extraLikertScale,1) == 3
            extraLikertScale = sortrows(extraLikertScale,"trial_definition_id");
            try
                T(T.user_id == users(iParticipant),:).qid_54 = extraLikertScale.answer_id(1);
                T(T.user_id == users(iParticipant),:).qid_55 = extraLikertScale.answer_id(2);
                T(T.user_id == users(iParticipant),:).qid_56 = extraLikertScale.answer_id(3);
            catch
                1;
            end
        end
    end
    % Add metadata
    T.study_id = repmat(studyIDs(s), height(T), 1);

    T.unique_code = str2double(strcat(string(T.user_id), string(T.study_id)));    
    
    T = T(ismember(T.unique_code, T_master_data.unique_code),:);
    
    T.condition = repmat(conditions(s), height(T), 1);
    T.video = repmat(videos(s), height(T), 1);

    T_cognitive_data = [T_cognitive_data; T];
end

end
