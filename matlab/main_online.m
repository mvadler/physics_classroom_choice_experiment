clc
clear all;
close all;
addpath('./')

% parameters
resultsDir = '../../../data/results/online';
studyIDs = {'1584','1587','1590', '1592','1593','1594'};
conditions = {'control','control','control','intervention','intervention','intervention'}; 
videos = [1,2,3,1,2, 3];
load('./canonicalLandmarks.mat');
X_can = canonicalLandmarks(:,[1,2]);
try
    data = load(fullfile(resultsDir, 'all_answers_master_online.mat'));
    % Access the table inside it
    T_master_data = data.T_master_data;
end
if ~exist('T_master_data', 'var')
    % filter participants
    T_master_data = filter_participants(resultsDir, studyIDs);
    T_master_data = sortrows(T_master_data,'unique_code');
    
    warning off;
    % load data
    T_cognitive = load_cognitive_data(resultsDir, studyIDs, conditions, videos, T_master_data); T_cognitive = sortrows(T_cognitive,'unique_code');
    T_demographics = load_demographics(resultsDir, studyIDs, conditions, videos, T_master_data); T_demographics = sortrows(T_demographics,'unique_code');
    T_pretest = load_pretest(resultsDir, studyIDs, conditions, videos, T_master_data); T_pretest = sortrows(T_pretest,'unique_code');
    T_posttest = load_posttest(resultsDir, studyIDs, conditions, videos, T_master_data);
    warning on;
    
    T_pretest.totalCorrect = total_correct_answers(T_pretest);
    T_posttest.totalCorrect = total_correct_answers(T_posttest);
    
    T_master_data.video = T_pretest.video;
    T_master_data.condition = T_pretest.condition;
    T_master_data.pretest = T_pretest.totalCorrect;
    T_master_data.posttest = T_posttest.totalCorrect;
    
    [mean(T_master_data.pretest(strcmp(T_master_data.condition,'control') & T_master_data.video == 1)), mean(T_master_data.posttest(strcmp(T_master_data.condition,'intervention')& T_master_data.video == 1))]
    [mean(T_master_data.pretest(strcmp(T_master_data.condition,'control') & T_master_data.video == 2)), mean(T_master_data.posttest(strcmp(T_master_data.condition,'intervention')& T_master_data.video == 2))]
    [mean(T_master_data.pretest(strcmp(T_master_data.condition,'control') & T_master_data.video == 3)), mean(T_master_data.posttest(strcmp(T_master_data.condition,'intervention')& T_master_data.video == 3))]
    
    % Cognitive Questionnaire
    
    % Enjoyment
    % q21, q22R, q23, q24R, q38
    %q21: I enjoyed watching this video very much
    % q22: I thought this was a boring video (R)
    % q23: While I was watching the video, I was thinking about how much I enjoyed it.
    % q24: This video did not hold my attention at all. (R)
    enjoyment = T_cognitive(:, {'qid_21', 'qid_22', 'qid_23', 'qid_24'});
    enjoyment(:,2) = 6 - enjoyment(:,2); % inverting reverse coded questions
    enjoyment(:,4) = 6 - enjoyment(:,4); % inverting reverse coded questions
    alpha = cronbach(table2array(enjoyment))
    fprintf('Cronbach alpha for enjoyment is consistent with a score of %.2f\n', alpha)
    enjoyment_score = sum(table2array(enjoyment),2);
    T_master_data.enjoyment_score = enjoyment_score;
    
    % Choice/Autonomy
    % q31R, q32, q38,           q52, q53
    %q31: I did this activity because I had no choice 
    %q32: I did this activity because I wanted to.
    %q38: I am satisfied with the video I watched., 'qid_52', 'qid_53'
    choice = T_cognitive(:, {'qid_31', 'qid_32', 'qid_38'});
    choice(:,1) = 6 - choice(:,1); % inverting reverse coded questions
    alpha = cronbach(table2array(choice))
    fprintf('Cronbach alpha for choice is consistent with a score of %.2f\n', alpha)
    choice_score = sum(table2array(choice),2);
    T_master_data.choice_score = choice_score;
    
    % Perceived Competence/Self-Efficacy
    % q27, q28, q29
    % q27: I'm pretty good at this topic
    % q28: After working with this topic for awhile, I felt pretty competent.
    % q29: I am satisfied with my performance with this topic.
    competence = T_cognitive(:, {'qid_27', 'qid_28', 'qid_29'});
    alpha = cronbach(table2array(competence))
    fprintf('Cronbach alpha for competence is consistent with a score of %.2f\n', alpha)
    competence_score = sum(table2array(competence),2);
    T_master_data.competence_score = competence_score;
    
    % % Motvation /Autonomy
    % % q31, q32, q35
    % % q31: I did this activity because I had no choice (R)
    % % q32: I did this activity because I wanted to.
    % % q35: The video felt personally relevant to me.
    % motivation = T_cognitive(:, {'qid_31', 'qid_32', 'qid_35'});
    % motivation(:,1) = 6 - motivation(:,1); % inverting reverse coded questions
    % alpha = cronbach(table2array(motivation))
    % fprintf('Cronbach alpha for competence is consistent with a score of %.2f\n', alpha)
    % motivation_score = sum(table2array(motivation),2);
    % T_master_data.motivation_score = motivation_score;
    % 
    % Effort / Concentration
    % q36, q37(R)
    % q36: I put a lot of effort into watching this video.
    % q37: I didn't try very hard to pay attention to the video. (R)
    % q56: How much did you concentrate during the video?
    effort = T_cognitive(:, {'qid_36', 'qid_37', 'qid_56'});
    effort(:,2) = 6 - effort(:,2); % inverting reverse coded questions
    alpha = cronbach(table2array(effort))
    fprintf('Cronbach alpha for competence is consistent with a score of %.2f\n', alpha)
    effort_score = sum(table2array(effort),2);
    T_master_data.effort_score = effort_score;
    
    % Cognitive Load
    % q46, q47, q48, q54
    % q46: The topic covered in the video was very complex.
    % q47: The explanations in the video were very unclear.
    % q48: The video covered concepts and definitions that I perceived as very complex.
    %-------------------
    % q54: In the video that I just finished I invested
    cognitive_load = T_cognitive(:, {'qid_46', 'qid_47','qid_48','qid_54'});
    alpha = cronbach(table2array(cognitive_load))
    fprintf('Cronbach alpha for competence is cognitive load with a score of %.2f\n', alpha)
    cognitive_load_score = sum(table2array(cognitive_load),2);
    T_master_data.cognitive_load_score = cognitive_load_score;
    
    %Perceived difficulty
    % q55
    % q55: The video that just finished was
    video_difficulty = T_cognitive(:, {'qid_55'});
    fprintf('Cronbach alpha for competence is cognitive load with a score of %.2f\n', alpha)
    T_master_data.video_difficulty = table2array(video_difficulty);
    
    % Learning Value
    % q50, q51
    % q50: The video really enhanced my understanding of the topic covered.
    % q51: The video really enhanced my understanding of concepts and definitions.
    learning_value = T_cognitive(:, {'qid_50', 'qid_51'});
    alpha = cronbach(table2array(learning_value))
    fprintf('Cronbach alpha for learning outcomes is consistent with a score of %.2f\n', alpha)
    learning_value_score = sum(table2array(learning_value),2);
    T_master_data.learning_value_score = learning_value_score;
    
    % Perceived familiarity with the topic
    baseline_knowledge = T_cognitive(:, {'qid_45'});
    T_master_data.baseline_knowledge = table2array(baseline_knowledge);
    
    % Video preferences
    % q52, q53
    % q52: I like watching videos that are assigned to me. R
    % q53: I like choosing my own videos.
    video_preferences = T_cognitive(:, {'qid_52', 'qid_53'});
    video_preferences(:,2) = 6 - video_preferences(:,2); % inverting reverse coded questions
    alpha = cronbach(table2array(video_preferences))
    fprintf('Cronbach alpha for competence is consistent with a score of %.2f\n', alpha)
    video_preferences_score = sum(table2array(video_preferences),2);
    T_master_data.video_preferences_score = video_preferences_score;

    % 
    % T_master_data.like_videos_assigned = T_cognitive.qid_52;
    % T_master_data.like_choosing_videos = T_cognitive.qid_53;
    % T_master_data.video = categorical(T_master_data.video);

    
    figure(1); hist(T_master_data.enjoyment_score); title('Enojyment')
    figure(2); hist(T_master_data.choice_score); title('Choice')
    figure(3); hist(T_master_data.competence_score); title('Competence')
    figure(4); hist(T_master_data.cognitive_load_score); title('Cognitive Load')
    figure(5); hist(T_master_data.video_difficulty); title('Video difficulty')
    figure(6); hist(T_master_data.baseline_knowledge); title('Baseline knowledge')
    figure(7); hist(T_master_data.effort_score); title('Effort')
    % figure(8); hist(T_master_data.motivation_score); title('Enojyment')
    
    
    %%
    % Save master CSV
    masterCSV = fullfile(resultsDir, 'all_answers_master_online.csv');
    writetable(T_master_data, masterCSV);
    fprintf('All trials loaded and saved to %s\n', masterCSV);
end
%%
% Path to save T_master_data
masterDataFile = fullfile(resultsDir, 'T_master_data.mat');
T_video_duration = readtable(fullfile(resultsDir,'../../selfreport', 'OnlineVideos.xlsx'));

eyeDatafile = fullfile(resultsDir, 'eye_data_file.mat');

varsInMemory = ...
    exist('dots_start_data','var') && ...
    exist('dots_end_data','var')   && ...
    exist('video_data','var');

if varsInMemory
    % 1) Variables already computed → save
    save(eyeDatafile, ...
         'dots_start_data', ...
         'dots_end_data', ...
         'video_data', ...
         '-v7.3');

elseif exist(eyeDatafile,'file')
    % 2) Load from file
    S = load(eyeDatafile);

    % Check variables exist in the file
    requiredVars = {'dots_start_data','dots_end_data','video_data'};
    missingVars = setdiff(requiredVars, fieldnames(S));

    if isempty(missingVars)
        dots_start_data = S.dots_start_data;
        dots_end_data   = S.dots_end_data;
        video_data      = S.video_data;
    else
        % 3) File exists but variables are missing → recompute
        fprintf('Missing variables in file: %s\n', strjoin(missingVars, ', '));
        [dots_start_data, dots_end_data, video_data] = process_face_data(T_master_data, resultsDir, T_video_duration, X_can);
        fprintf('Processing finished. Saving final T_master_data...\n');
        save(eyeDatafile, ...
             'dots_start_data', ...
             'dots_end_data', ...
             'video_data', ...
             '-v7.3');
    end

else
    % 3) File does not exist → recompute
    [dots_start_data, dots_end_data, video_data] = process_face_data(T_master_data, resultsDir, T_video_duration, X_can);
    fprintf('Processing finished. Saving final T_master_data...\n');
    save(eyeDatafile, ...
         'dots_start_data', ...
         'dots_end_data', ...
         'video_data', ...
         '-v7.3');
end
%%

targetFs = 100;
% % participants x samples x dimensions
% blendshapes = load_blendshape_matrices( ...
%                     T_master_data, ...
%                     resultsDir, ...
%                     T_video_duration, ...
%                     targetFs);
% 
% blendshapeNames = {
%     'browDownLe'
%     'browDownRight'
%     'browInnerUp'
%     'browOuterUpLe'
%     'browOuterUpRight'
%     'cheekPu'
%     'cheekSquintLe'
%     'cheekSquintRight'
%     'eyeBlinkLe'
%     'eyeBlinkRight'
%     'eyeLookDownLe'
%     'eyeLookDownRight'
%     'eyeLookInLe'
%     'eyeLookInRight'
%     'eyeLookOutLe'
%     'eyeLookOutRight'
%     'eyeLookUpLe'
%     'eyeLookUpRight'
%     'eyeSquintLe'
%     'eyeSquintRight'
%     'eyeWideLe'
%     'eyeWideRight'
%     'jawForward'
%     'jawLe'
%     'jawOpen'
%     'jawRight'
%     'mouthClose'
%     'mouthDimpleLe'
%     'mouthDimpleRight'
%     'mouthFrownLe'
%     'mouthFrownRight'
%     'mouthFunnel'
%     'mouthLe'
%     'mouthLowerDownLe'
%     'mouthLowerDownRight'
%     'mouthPressLe'
%     'mouthPressRight'
%     'mouthPucker'
%     'mouthRight'
%     'mouthRollLower'
%     'mouthRollUpper'
%     'mouthShrugLower'
%     'mouthShrugUpper'
%     'mouthSmileLe'
%     'mouthSmileRight'
%     'mouthStretchLe'
%     'mouthStretchRight'
%     'mouthUpperUpLe'
%     'mouthUpperUpRight'
%     'noseSneerLe'
%     'noseSneerRight'
%     'tongueOut'
% };
% 
% % Compute blendshape ISC for each participant for this video
% for iVideo = 1:3
%     video_duration = T_video_duration.duration(iVideo);
%     % Participants for this video
%     idxVideo = T_master_data.video == string(iVideo);
%     M_StartDotsData = blendshapes(idxVideo,:,:);
%     numP = sum(idxVideo);
%     % Determine size
%     T = targetFs*video_duration;      % number of samples
%     M = size(M_StartDotsData, 3)-1;      % number of blendshape features
% 
%     % Build data cube: [T × M × numP]
%     meanISC = nan(T, M);
%     for m = 2:M
%             meanISC(:,m-1) = mean(M_StartDotsData(:,1:T,m),1, 'omitnan');
%     end
% 
%     % Loop over participants and compute ISC
%     idxParticipants = find(idxVideo);
% 
%     for i = 1:numel(idxParticipants)
%         participantIdx = idxParticipants(i);
%         blendMat = squeeze(blendshapes(participantIdx,:,:));
% 
%         if isequal(blendMat,0)
%             continue
%         end
% 
%         % Loop over columns (skip column 1: timestamp)
%         for j = 2:M
%             colName = blendshapeNames{j-1};   % because matrices have no column names
%             ISC_colName = "ISC_" + colName;
% 
%             % Compute ISC: your function ISC(x, mean(x))
%             ISC_value = persubjectISCeye(blendMat(1:T,j), meanISC(:,j));
% 
%             % Save ISC value
%             T_master_data.(ISC_colName)(participantIdx) = ISC_value;
%         end
%     end
% end
% 
% %% ISC blendshpaes
% 
% % Compute blendshapeISC for each participant for this video
% for iVideo = 1:3
% 
%     % Participants for this video
%     idxVideo = T_master_data.video == string(iVideo);
%     M_StartDotsData = T_master_data.blendshapes(idxVideo);
% 
%     % Remove failures (value = 0)
%     validData = M_StartDotsData(~cellfun(@(x) isequal(x,0), M_StartDotsData));
%     numP = numel(validData);
% 
%     if numP < 2
%         warning("Not enough participants for video %d", iVideo);
%         continue
%     end
% 
%     % --- Compute mean matrix directly ---
%     % Initialize accumulator
%     meanData = zeros(size(validData{1}));
% 
%     for p = 1:numP
%         meanData = meanData + validData{p};
%     end
% 
%     % Final mean
%     meanData = meanData / numP;
% 
%     % --- Compute ISC for each participant ---
%     idxParticipants = find(idxVideo);
% 
%     for i = 1:numel(idxParticipants)
%         participantIdx = idxParticipants(i);
%         blendMat = T_master_data.blendshapes{participantIdx};
% 
%         % Skip missing
%         if isequal(blendMat,0)
%             continue
%         end
% 
%         % Columns (skip column 1 = timestamp)
%         M = size(blendMat, 2);
% 
%         for j = 2:M
%             % Create variable name
%             colName = sprintf("BS_%d", j);
%             ISC_colName = "ISC_" + colName;
% 
%             % Create column if needed
%             if ~ismember(ISC_colName, T_master_data.Properties.VariableNames)
%                 T_master_data.(ISC_colName) = NaN(height(T_master_data),1);
%             end
% 
%             % Compute ISC for column j
%             ISC_value = persubjectISCeye(blendMat(:,j), meanData(:,j));
% 
%             % Store
%             T_master_data.(ISC_colName)(participantIdx) = ISC_value;
%         end
%     end
% end

%%
M_StartDotsData = convertToMatrix(T_master_data, 1500, dots_start_data);
M_EndDotsData = convertToMatrix(T_master_data, 1500, dots_end_data);
M_VideoData = convertToMatrix(T_master_data, max(T_video_duration.duration)*targetFs, video_data);

%% getting ISC for participants

for iVideo = 1:3

    idx = T_master_data.video == iVideo;
    duration = T_video_duration.duration(iVideo);

    means_x_dots_beginning = mean(mean(M_StartDotsData(idx,600:1500,2:end,1),3,'omitnan'),1,'omitnan');
    means_y_dots_beginning = mean(mean(M_StartDotsData(idx,600:1500,2:end,2),3,'omitnan'),1,'omitnan');

    means_x_dots_end = mean(mean(M_EndDotsData(idx,600:1500,2:end,1),3,'omitnan'),1,'omitnan');
    means_y_dots_end = mean(mean(M_EndDotsData(idx,600:1500,2:end,2),3,'omitnan'),1,'omitnan');

    means_x_video = mean(mean(M_VideoData(idx,1:duration*targetFs,2:end,1),3,'omitnan'),1,'omitnan');
    means_y_video = mean(mean(M_VideoData(idx,1:duration*targetFs,2:end,2),3,'omitnan'),1,'omitnan');

    % T_master_data subset
    T = T_master_data(idx,:);
    
    % Map the selected participants to actual row numbers in the matrices
    participantIndices = find(idx);  % indices in the full data matrices
    
    for i = 1:numel(participantIndices)
        pIdx = participantIndices(i);             % row in M_*Data matrices
        participantCode = T_master_data.unique_code(pIdx);  % unique code for this participant
    
        % Compute ISC values
        ISC_x_dots_beginning = persubjectISCeye(mean(M_StartDotsData(pIdx,600:1497,2:end,1),3,'omitnan')', means_x_dots_beginning(1:end-3)');
    
        ISC_y_dots_beginning = persubjectISCeye(mean(M_StartDotsData(pIdx,600:1497,2:end,2),3,'omitnan')', means_y_dots_beginning(1:end-3)');
    
        ISC_x_dots_end = persubjectISCeye(mean(M_EndDotsData(pIdx,600:1497,2:end,1),3,'omitnan')', means_x_dots_end(1:end-3)');
    
        ISC_y_dots_end = persubjectISCeye(mean(M_EndDotsData(pIdx,600:1497,2:end,2),3,'omitnan')', means_y_dots_end(1:end-3)');
    
        ISC_x_video = persubjectISCeye( mean(M_VideoData(pIdx,1:duration*targetFs,2:end,1),3,'omitnan')', means_x_video');
    
        ISC_y_video = persubjectISCeye( mean(M_VideoData(pIdx,1:duration*targetFs,2:end,2),3,'omitnan')', means_y_video');
    
        % Save results back to T_master_data by matching participant code
        T_master_data.ISC_dots_beginning(T_master_data.unique_code == participantCode) = mean([ISC_x_dots_beginning, ISC_y_dots_beginning]);
    
        T_master_data.ISC_dots_end(T_master_data.unique_code == participantCode) = mean([ISC_x_dots_end, ISC_y_dots_end]);
    
        T_master_data.ISC_video(T_master_data.unique_code == participantCode) = mean([ISC_x_video, ISC_y_video]);
    end

end

%% 
% T_master_data.ISC_mouth = mean([T_master_data.ISC_mouthPucker, T_master_data.ISC_mouthRight, T_master_data.ISC_mouthLe, T_master_data.ISC_mouthRollLower, T_master_data.ISC_mouthRollUpper], 2, 'omitnan')
% T_master_data.ISC_eyes = mean([T_master_data.ISC_eyeLookDownLe, T_master_data.ISC_eyeLookDownRight, T_master_data.ISC_eyeLookUpLe, T_master_data.ISC_eyeSquintRight, T_master_data.ISC_eyeLookUpRight], 2, 'omitnan')

T_analysis = T_master_data;
% cleaning data
T_analysis(T_analysis.ISC_dots_beginning < 0.2,:) = [];
T_analysis(T_analysis.ISC_dots_end < 0.2,:) = [];

modelPerf = fitlme(T_analysis, 'posttest  ~ video + condition  + effort_score + cognitive_load_score ') %+ ISC_video+ choice_score+ video_preferences_score

modelISCeyes = fitlme(T_analysis, 'ISC_video  ~ video + condition  + effort_score ') %+ choice_score+ cognitive_load_score+ video_preferences_score

%modelISCmouth = fitlme(T_analysis, 'ISC_mouth  ~ video + condition + choice_score + effort_score + posttest + choice_score +competence_score + like_choosing_videos')
