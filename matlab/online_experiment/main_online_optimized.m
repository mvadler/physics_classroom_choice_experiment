clc
clear all;
close all;
addpath('./')

% parameters
resultsDir = '../../data/results/';
studyIDs = {'1584','1587','1590', '1592','1593','1594'};
conditions = {'control','control','control','intervention','intervention','intervention'}; 
videos = [1,2,3,1,2, 3];
load('./canonicalLandmarks.mat');
X_can = canonicalLandmarks(:,[1,2]);

try 
    data = load(fullfile(resultsDir, 'T_master_data.mat'));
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
    % q22: 	I thought this was a boring video (R)
    % q23: While I was watching the video, I was thinking about how much I enjoyed it.
    % q24: This video did not hold my attention at all. (R)
    % q38: I am satisfied with the video I watched.
    enjoyment = T_cognitive(:, {'qid_21', 'qid_22', 'qid_23', 'qid_24', 'qid_38'});
    enjoyment(:,2) = 6 - enjoyment(:,2); % inverting reverse coded questions
    enjoyment(:,4) = 6 - enjoyment(:,4); % inverting reverse coded questions
    alpha = cronbach(table2array(enjoyment))
    fprintf('Cronbach alpha for enjoyment is consistent with a score of %.2f\n', alpha)
    enjoyment_score = sum(table2array(enjoyment),2);
    T_master_data.enjoyment_score = enjoyment_score;
    
    % Choice/Autonomy
    % q31R, q32, q38, q52, q53
    %q31: I did this activity because I had no choice
    %q32: C32	I did this activity because I wanted to.
    % q38: I am satisfied with the video I watched.
    choice = T_cognitive(:, {'qid_31', 'qid_32', 'qid_38', 'qid_52', 'qid_53'});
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
    
    % Motvation /Autonomy
    % q31, q32, q35
    % q31: I did this activity because I had no choice (R)
    % q32: I did this activity because I wanted to.
    % q35: The video felt personally relevant to me.
    motivation = T_cognitive(:, {'qid_31', 'qid_32', 'qid_35'});
    motivation(:,1) = 6 - motivation(:,1); % inverting reverse coded questions
    alpha = cronbach(table2array(motivation))
    fprintf('Cronbach alpha for competence is consistent with a score of %.2f\n', alpha)
    motivation_score = sum(table2array(motivation),2);
    T_master_data.motivation_score = motivation_score;
    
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
    % q52: I like watching videos that are assigned to me.
    % q53: I like choosing my own videos.
    video_preferences = T_cognitive(:, {'qid_52', 'qid_53'});
    
    T_master_data.like_videos_assigned = T_cognitive.qid_52;
    T_master_data.like_choosing_videos = T_cognitive.qid_53;
    T_master_data.video = categorical(T_master_data.video);
    
    %model = fitlme(T_master_data, 'posttest  ~ pretest + video + condition + enjoyment_score + choice_score + competence_score + effort_score + cognitive_load_score + baseline_knowledge + learning_value_score + like_videos_assigned + like_choosing_videos + video_difficulty')
    
    %% deberia filtrar algunos participantes (prestan poca atencion, answer time muy bajo)
    
    
    %%
    % Save master CSV
    masterCSV = fullfile(resultsDir, 'all_answers_master_online.csv');
    writetable(T_master_data, masterCSV);
    fprintf('All trials loaded and saved to %s\n', masterCSV);
end
%%

% Video durations table
T_video_duration = readtable(fullfile(resultsDir,'../selfreport', 'OnlineVideos.xlsx'));

% Choose chunk size for safety (not required here since saving per participant)
% chunkSize = 1; % we're doing 1 participant at a time (per-file saving)

% Which participants to run? (1..N)
N = height(T_master_data);

fprintf('Found %d participants in T_master_data. Saving per-participant files to:\n%s\n', N, participantDir);

% loop participants
for s = 1:N
    % meta
    studyID = T_master_data.study_id(s);
    userID  = T_master_data.user_id(s);
    outName = sprintf('participant_%s_%s.mat', num2str(studyID), num2str(userID));
    outPath = fullfile(participantDir, outName);

    % skip if already processed
    if exist(outPath, 'file')
        fprintf('(%d/%d) Skipping user %s (already processed)\n', s, N, num2str(userID));
        continue;
    end

    fprintf('(%d/%d) Processing user %s (study %s) ...\n', s, N, num2str(userID), num2str(studyID));
    try
        studyFolderPath = fullfile(resultsDir, num2str(studyID));
        % Basic checks
        if ~exist(studyFolderPath, 'dir')
            warning('Study folder missing: %s. Skipping.', studyFolderPath);
            save(outPath, 'studyID', 'userID', 'errorFlag', 'errorMessage', '-v7.3');
            continue;
        end

        % load small CSVs
        T_video_events = readtable(fullfile(studyFolderPath, 'video_events.csv'));
        T_data_points  = readtable(fullfile(studyFolderPath, 'data_points.csv'));

        % landmark JSON path
        landmarkFile = fullfile(studyFolderPath, 'face_landmark', ...
            sprintf('%s_%s_face_landmark_uncompressed.json', num2str(studyID), num2str(userID)));

        % Load landmarks & blendshapes for this single participant
        [T_landmarks, T_blendshapes_all] = loadMediapipeFaceData( ...
            landmarkFile, ...
            T_video_events(T_video_events.user_id == userID, :), ...
            T_data_points(T_data_points.user_id == userID, :) ...
        );

        % indices for affine
        idx_include = 1 + [10,  338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288,...
                           58,  132, 93,  234, 127, 162, 21,  54,  103, 67,  109 , 68,...
                           104, 69,197,195,5, 108, 151,299,333,298,301,71,4,337];

        % videoDuration (scalar) for this participant's study
        videoDuration = T_video_duration.duration(T_video_duration.study == studyID);

        % Resample and transform -- keep only necessary outputs
        T_landmarks_video = resample(videoDuration, T_landmarks.main, 100);
        T_landmarks_dotsStart = resampleDots(videoDuration, T_landmarks.beginningDots, 100);
        T_landmarks_dotsEnd = resampleDots(videoDuration, T_landmarks.endDots, 100);
        
        remove T_landmarks

        T_landmarks_transformed_main = applyAffine(T_landmarks_video, X_can, idx_include);
        T_landmarks_transformed_beginningDots = applyAffine(T_landmarks_dotsStart, X_can, idx_include);
        T_landmarks_transformed_endDots = applyAffine(T_landmarks_dotsEnd, X_can, idx_include);

        % % Minimal struct to save for this participant
        % landmarks = struct();
        % landmarks.video = T_landmarks_video;
        % landmarks.beginningDots = T_landmarks_dotsStart;
        % landmarks.endDots = T_landmarks_dotsEnd;

        transformed = struct();
        transformed.studyId = studyID;
        transformed.userID = userID;
        transformed.video = T_landmarks_transformed_main;
        transformed.beginningDots = T_landmarks_transformed_beginningDots;
        transformed.endDots = T_landmarks_transformed_endDots;

        % Save per-participant (single file). Use -v7.3 for large arrays
        save(outPath, 'transformed', 'T_blendshapes_all', '-v7.3');

        % clear large variables immediately
        clear T_landmarks T_blendshapes_all T_landmarks_video T_landmarks_dotsStart T_landmarks_dotsEnd ...
              T_landmarks_transformed_main T_landmarks_transformed_beginningDots T_landmarks_transformed_endDots

        fprintf('Saved participant file: %s\n', outPath);

    catch ME
        % On error, save an error marker file so you can resume without re-running
        warning('Error processing user %s (study %s): %s', num2str(userID), num2str(studyID), ME.message);
        errorFlag = true;
        errorMessage = ME.message;
        save(outPath, 'studyID', 'userID', 'errorFlag', 'errorMessage', '-v7.3');
        % ensure large variables cleared
        clearvars -except resultsDir participantDir T_master_data T_video_duration X_can s N;
    end

    % quick memory cleanup (don't call pack repeatedly on network drives)
    clearvars -except resultsDir participantDir T_master_data T_video_duration X_can s N;
    pause(0.05); % tiny pause to let OS reclaim memory
end

fprintf('\nAll participants loop finished. Per-participant files are in:\n%s\n', participantDir);
fprintf('To combine all participants later, run a separate merge script that loads each file.\n');
