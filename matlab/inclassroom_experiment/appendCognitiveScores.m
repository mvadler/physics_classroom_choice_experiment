function T_master_data = appendCognitiveScores(T_cognitive, T_master_data, studyIdx)
% APPENDCOGNITIVESCORES
% Appends cognitive questionnaire scores to T_master_data
% using a user-specified study index (e.g., 1, 2, 3)
% Matches rows by EMPLID

suffix = ['_' num2str(studyIdx)];

fprintf('Appending cognitive scores with suffix %s\n', suffix);

%% Match rows by EMPLID
[isMatch, idxCognitive] = ismember(T_master_data.EmplID, T_cognitive.EMPLID);

if ~any(isMatch)
    warning('No matching EMPLIDs found between T_master_data and T_cognitive.');
    return;
end

% Preallocate all new columns with NaN
numRows = height(T_master_data);

T_master_data.(['enjoyment_score' suffix]) = NaN(numRows,1);
T_master_data.(['choice_score' suffix]) = NaN(numRows,1);
T_master_data.(['competence_score' suffix]) = NaN(numRows,1);
T_master_data.(['motivation_score' suffix]) = NaN(numRows,1);
T_master_data.(['effort_score' suffix]) = NaN(numRows,1);
T_master_data.(['cognitive_load_score' suffix]) = NaN(numRows,1);
T_master_data.(['learning_value_score' suffix]) = NaN(numRows,1);
T_master_data.(['baseline_knowledge' suffix]) = NaN(numRows,1);
T_master_data.(['like_videos_assigned' suffix]) = NaN(numRows,1);
T_master_data.(['like_choosing_videos' suffix]) = NaN(numRows,1);

%% pending
% Likert_qid_16: Having a choice made me try harder while watching the video.
% Likert_qid_17: Choosing the video increased my motivation to learn the topic.
% Likert_qid_18: I think I am pretty good at this topic.
% Likert_qid_23 I felt I had a real choice about which video to watch.
% Likert_qid_24: Because I chose the video, I felt more ownership of what I learned.
% Likert_qid_29: I am confident I chose the best video for me.
% Likert_qid_30: I would choose the same video again.
% Likert_qid_31: I wish I had chosen a different video.
% Likert_qid_32: I found the process of choosing a video difficult.
% Likert_qid_33: There were too many options to choose from.
% Likert_qid_34: I felt rushed when I had to choose.
% Likert_qid_35: Before today, I was very familiar with this topic.

%% ENJOYMENT
enjoyment = T_cognitive(idxCognitive(isMatch), {'Likert_qid_11', 'Likert_qid_12', 'Likert_qid_13', 'Likert_qid_14', 'Likert_qid_27'});
enjoyment{:,2} = 6 - enjoyment{:,2};
enjoyment{:,4} = 6 - enjoyment{:,4};

data = table2array(enjoyment);
data(any(isnan(data),2), :) = [];  % remove rows with any NaN
alpha = cronbach(data);
fprintf('Cronbach alpha for enjoyment (%s) = %.2f\n', suffix, alpha)

T_master_data.(['enjoyment_score' suffix])(isMatch) = sum(table2array(enjoyment), 2);

%% CHOICE / AUTONOMY
choice = T_cognitive(idxCognitive(isMatch), {'Likert_qid_15', 'Likert_qid_16', 'Likert_qid_22', 'Likert_qid_23', 'Likert_qid_28', 'Likert_qid_29', 'Likert_qid_30', 'Likert_qid_31'}); %, 'Likert_qid_32', 'Likert_qid_33'
choice{:,7} = 6 - choice{:,7};

data = table2array(choice);
data(any(isnan(data),2), :) = [];  % remove rows with any NaN
alpha = cronbach(data);
fprintf('Cronbach alpha for choice (%s) = %.2f\n', suffix, alpha)

T_master_data.(['choice_score' suffix])(isMatch) = sum(table2array(choice), 2);

%% PERCEIVED COMPETENCE
competence = T_cognitive(idxCognitive(isMatch), {'Likert_qid_18', 'Likert_qid_19', 'Likert_qid_17'});

data = table2array(competence);
data(any(isnan(data),2), :) = [];
alpha = cronbach(data);
fprintf('Cronbach alpha for competence (%s) = %.2f\n', suffix, alpha)

T_master_data.(['competence_score' suffix])(isMatch) = sum(table2array(competence), 2);

%% MOTIVATION
motivation = T_cognitive(idxCognitive(isMatch), {'Likert_qid_20', 'Likert_qid_21', 'Likert_qid_24'});
motivation{:,1} = 6 - motivation{:,1};

data = table2array(motivation);
data(any(isnan(data),2), :) = [];
alpha = cronbach(data);
fprintf('Cronbach alpha for motivation (%s) = %.2f\n', suffix, alpha)

T_master_data.(['motivation_score' suffix])(isMatch) = sum(table2array(motivation), 2);

%% EFFORT / CONCENTRATION
effort = T_cognitive(idxCognitive(isMatch), {'Likert_qid_25', 'Likert_qid_26'});
effort{:,2} = 6 - effort{:,2};

data = table2array(effort);
data(any(isnan(data),2), :) = [];
alpha = cronbach(data);
fprintf('Cronbach alpha for effort (%s) = %.2f\n', suffix, alpha)

T_master_data.(['effort_score' suffix])(isMatch) = sum(table2array(effort), 2);

%% COGNITIVE LOAD
cognitive_load = T_cognitive(idxCognitive(isMatch), {'Likert_qid_35', 'Likert_qid_36', 'Likert_qid_37'});
cognitive_load{:,2} = 6 - cognitive_load{:,2};

data = table2array(cognitive_load);
data(any(isnan(data),2), :) = [];

if ~isempty(data)
    alpha = cronbach(data);
    fprintf('Cronbach alpha for cognitive load (%s) = %.2f\n', suffix, alpha)
    T_master_data.(['cognitive_load_score' suffix])(isMatch) = sum(table2array(cognitive_load), 2);
end

%% LEARNING VALUE
learning_value = T_cognitive(idxCognitive(isMatch), {'Likert_qid_38', 'Likert_qid_39'});

data = table2array(learning_value);
data(any(isnan(data),2), :) = [];

if ~isempty(data)
    alpha = cronbach(data);
    fprintf('Cronbach alpha for learning value (%s) = %.2f\n', suffix, alpha)
    T_master_data.(['learning_value_score' suffix])(isMatch) = sum(table2array(learning_value), 2);
end
%% BASELINE KNOWLEDGE
baseline_knowledge = T_cognitive(idxCognitive(isMatch), {'Likert_qid_34'});

if ~isempty(data)
    T_master_data.(['baseline_knowledge' suffix])(isMatch) = sum(table2array(baseline_knowledge), 2);
end
%% VIDEO PREFERENCES
if ~isempty(data)
    T_master_data.(['like_videos_assigned' suffix])(isMatch) = T_cognitive.Likert_qid_40(idxCognitive(isMatch));
    T_master_data.(['like_choosing_videos' suffix])(isMatch) = T_cognitive.Likert_qid_41(idxCognitive(isMatch));
end
end
