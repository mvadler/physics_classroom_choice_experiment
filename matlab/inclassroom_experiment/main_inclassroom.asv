clc;
clear;
close all;

addpath('./')

% parameters
resultsDir = '../../../data/results/inclassroom_experiment';
studyIDs = {'1613'};

load('./canonicalLandmarks.mat');
X_can = canonicalLandmarks(:,[1,2]);
%% PRETEST

studyIDs = {'1613'};

% filter participants
warning off; % Warning: Column headers from the file were modified to make them valid MATLAB identifiers
T_master_data = filter_participants_classroom(resultsDir, studyIDs);

% load data
[T_master_data,~] = load_demographics_classroom(resultsDir, studyIDs, T_master_data);
T_cognitive = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data); 
T_pretest = load_pretest_classroom(resultsDir, studyIDs, T_master_data);
%T_posttest = load_posttest(resultsDir, studyIDs, conditions, videos, T_master_data);
warning on;

%T_posttest.totalCorrect = total_correct_answers(T_posttest);
T_pretest.totalCorrect = total_correct_answers(T_pretest);

[found, loc] = ismember(T_master_data.user_id, T_pretest.user_id);
T_master_data.preTestScore = nan(height(T_master_data), 1);
T_master_data.preTestScore(found) = T_pretest.totalCorrect(loc(found));

 
[T_master_data, motivationData] = loadMotivationData(resultsDir, studyIDs, T_master_data);


%% CONSENT FORM

studyIDs = {'1619'};

T_master_data = load_consent_form_classroom(resultsDir, studyIDs, T_master_data);

% 0: control; 1: intervention
T_master_data.condition(strcmp(T_master_data.Section,"BC")) = 0;
T_master_data.condition(strcmp(T_master_data.Section,"BC2")) = 1;
T_master_data.condition(strcmp(T_master_data.Section,"B3")) = 0;
T_master_data.condition(strcmp(T_master_data.Section,"BC4")) = 1;
T_master_data.condition(strcmp(T_master_data.Section,"BC5")) = -1;

% withdrawn consent
T_master_data(T_master_data.EmplID == 23631759,:).consented = 0;
T_master_data(T_master_data.EmplID == 24225537,:).consented = 0;

%% 1st ASSIGNMENT

studyIDs = {'1669','1670','1671','1672','1673','1674'};%

T_master_data.Assignment1_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_1] = load_assignment(resultsDir, studyIDs, T_master_data,1);

T_cognitive_1 = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data);
T_master_data = appendCognitiveScores(T_cognitive_1, T_master_data, 1);

%% 2st ASSIGNMENT

studyIDs = {'1675','1676','1677','1682','1680','1681'};%

T_master_data.Assignment2_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_2] = load_assignment(resultsDir, studyIDs, T_master_data,2);

T_cognitive_2 = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data);
T_master_data = appendCognitiveScores(T_cognitive_2, T_master_data, 2);


%% 3rd ASSIGNMENT

studyIDs = {'1691','1692','1693','1694','1695','1696'};%'

T_master_data.Assignment3_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_3] = load_assignment(resultsDir, studyIDs, T_master_data,3);

T_cognitive_3 = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data);
T_master_data = appendCognitiveScores(T_cognitive_3, T_master_data, 3);

%% 4th ASSIGNMENT

studyIDs = {'1711','1712','1713','1708','1709','1710'};%'

T_master_data.Assignment4_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_4] = load_assignment(resultsDir, studyIDs, T_master_data,4);

T_cognitive_4 = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data);
T_master_data = appendCognitiveScores(T_cognitive_4, T_master_data, 4);

%% 5th ASSIGNMENT

studyIDs = {'1729','1730','1731','1732','1733','1734'};%'

T_master_data.Assignment5_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_5] = load_assignment(resultsDir, studyIDs, T_master_data,5);

T_cognitive_5 = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data);
T_master_data = appendCognitiveScores(T_cognitive_5, T_master_data, 5);

%% 6th ASSIGNMENT

studyIDs = {'1748','1749','1750','1751','1752','1753'};%'

T_master_data.Assignment6_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_6] = load_assignment(resultsDir, studyIDs, T_master_data,6);

T_cognitive_6 = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data);
T_master_data = appendCognitiveScores(T_cognitive_6, T_master_data, 6);

%% 7th ASSIGNMENT

studyIDs = {'1760','1761','1762','1763','1764','1765'};%'

T_master_data.Assignment7_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_7] = load_assignment(resultsDir, studyIDs, T_master_data,7);

T_cognitive_7 = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data);
T_master_data = appendCognitiveScores(T_cognitive_7, T_master_data, 7);

%% POST TEST

studyIDs = {'1769'};

% filter participants
warning off; % Warning: Column headers from the file were modified to make them valid MATLAB identifiers

% load data
[T_master_data,T_demographics] = load_demographics_posttest_classroom(resultsDir, studyIDs, T_master_data);
T_master_data = load_assignment_posttest(resultsDir, studyIDs, T_master_data);
%T_posttest = load_posttest(resultsDir, studyIDs, conditions, videos, T_master_data);
warning on;

%%
% Cell array: one cell per assignment, each with 6 study IDs
allStudyIDSets = {
    {'1669','1670','1671','1672','1673','1674'}
    {'1675','1676','1677','1682','1680','1681'}
    {'1691','1692','1693','1694','1695','1696'}
    {'1711','1712','1713','1708','1709','1710'}
    {'1729','1730','1731','1732','1733','1734'}
    {'1748','1749','1750','1751','1752','1753'}
    {'1760','1761','1762','1763','1764','1765'}
};

nAssignments = numel(allStudyIDSets);
targetFs = 50;

for a = 1:nAssignments

    fprintf('\n===== Processing Assignment %d =====\n', a);

    % ---------- File paths ----------
    faceDotsFile = fullfile(resultsDir, sprintf('assignment_%d_faceDots.mat', a));

    sheetName = sprintf('Lab %d', a);

    % ---------- Load video durations ----------
    warning off;
    T_video_duration = readtable(fullfile(resultsDir, '../../selfreport/videos', 'Videos_data.xlsx'), 'Sheet', sheetName);
    warning on;

    studyIDs = allStudyIDSets{a};

    % ---------- Load OR compute face data ----------
    if isfile(faceDotsFile)
        fprintf('Loading existing face data for Assignment %d\n', a);
        load(faceDotsFile, 'dots_start_data', 'dots_end_data', 'video_data');
    else
        fprintf('Computing face data for Assignment %d\n', a);

        [dots_start_data, dots_end_data, video_data] =  process_face_data(T_master_data, resultsDir, T_video_duration, X_can, studyIDs);

        save(faceDotsFile, 'dots_start_data', 'dots_end_data', 'video_data', '-v7.3');
    end

    % ---------- Convert to numeric matrices ----------
    M_StartDotsData = convertToMatrix(T_master_data, 1500, dots_start_data);
    M_EndDotsData   = convertToMatrix(T_master_data, 1500, dots_end_data);

    maxT = max(T_video_duration.Duration) * targetFs;
    M_VideoData = convertToMatrix(T_master_data, maxT, video_data);

    % ---------- Compute ISC ----------
    T_master_data = compute_ISC_per_assignment(T_master_data, T_video_duration, M_StartDotsData, M_EndDotsData, M_VideoData, targetFs, a);

    fprintf('Assignment %d finished successfully.\n', a);

end

M_StartDotsData(M_StartDotsData(:,:,:,1) < 0) = 0;
M_StartDotsData(M_StartDotsData(:,:,:,1) > 1) = 1;
[val,idx] = sort(T_master_data.ISC_assignment1_dots_beginning)

gazeOnly = M_StartDotsData(:, :, 2:10, :);
meanGaze = mean(gazeOnly, 3);
meanGaze = squeeze(meanGaze);
figure; imagesc(meanGaze(idx, :, 1)); colorbar; clim([0 1]);

T_master_data.ISC_mean_dots_beginning  = median([T_master_data.ISC_assignment1_dots_beginning, T_master_data.ISC_assignment2_dots_beginning, T_master_data.ISC_assignment3_dots_beginning, T_master_data.ISC_assignment4_dots_beginning, T_master_data.ISC_assignment5_dots_beginning, T_master_data.ISC_assignment6_dots_beginning, T_master_data.ISC_assignment7_dots_beginning],2,'omitnan');
T_master_data.ISC_mean_dots_end = median([T_master_data.ISC_assignment1_dots_end, T_master_data.ISC_assignment2_dots_end, T_master_data.ISC_assignment3_dots_end, T_master_data.ISC_assignment4_dots_end, T_master_data.ISC_assignment5_dots_end, T_master_data.ISC_assignment6_dots_end, T_master_data.ISC_assignment7_dots_end],2,'omitnan');
T_master_data.ISC_mean_video = median([T_master_data.ISC_assignment1_video, T_master_data.ISC_assignment2_video, T_master_data.ISC_assignment3_video, T_master_data.ISC_assignment4_video, T_master_data.ISC_assignment5_video, T_master_data.ISC_assignment6_video, T_master_data.ISC_assignment7_video],2,'omitnan');

%% Midterms and finals

warning off; G = readtable("../../../data/203 grades fa 25.xlsx"); warning on;
[tf, idx] = ismember(T_master_data.EmplID, G.Var3);
T_master_data.exam1(tf) = G.exam1(idx(tf));
T_master_data.exam2(tf) = G.exam1_2(idx(tf));
T_master_data.exam3(tf) = G.exam1_3(idx(tf));
T_master_data.final(tf) = G.final(idx(tf));

T_master_data = loadDigitSpan(resultsDir, T_master_data);

%% Clean data

T_master_data_copy = T_master_data;
% T_master_data.ISC_assignment1_video(T_master_data.ISC_assignment1_dots_beginning < 0.1 | T_master_data.ISC_assignment1_dots_end < 0.1) = NaN;
% T_master_data.ISC_assignment1_video(T_master_data.ISC_assignment2_dots_beginning < 0.1 | T_master_data.ISC_assignment2_dots_end < 0.1) = NaN;
% T_master_data.ISC_assignment1_video(T_master_data.ISC_assignment3_dots_beginning < 0.1 | T_master_data.ISC_assignment3_dots_end < 0.1) = NaN;
% T_master_data.ISC_assignment1_video(T_master_data.ISC_assignment4_dots_beginning < 0.1 | T_master_data.ISC_assignment4_dots_end < 0.1) = NaN;
% T_master_data.ISC_assignment1_video(T_master_data.ISC_assignment5_dots_beginning < 0.1 | T_master_data.ISC_assignment5_dots_end < 0.1) = NaN;
% T_master_data.ISC_assignment1_video(T_master_data.ISC_assignment6_dots_beginning < 0.1 | T_master_data.ISC_assignment6_dots_end < 0.1) = NaN;
% T_master_data.ISC_assignment1_video(T_master_data.ISC_assignment7_dots_beginning < 0.1 | T_master_data.ISC_assignment7_dots_end < 0.1) = NaN;

%% Create tables

T_analysis = T_master_data(T_master_data.consented == 1 & T_master_data.condition ~= -1,:);
T = T_master_data(strcmp(T_master_data.Section,"BC") | strcmp(T_master_data.Section,"BC2") | strcmp(T_master_data.Section,"BC3") | strcmp(T_master_data.Section,"BC4"), :);

%% create analysis tables

T_analysis.meanAssignment = nanmean([T_analysis.Assignment1_answers, T_analysis.Assignment2_answers, T_analysis.Assignment3_answers, T_analysis.Assignment4_answers, T_analysis.Assignment5_answers, T_analysis.Assignment6_answers, T_analysis.Assignment7_answers], 2);
T_analysis.meanExams = nanmean([T_analysis.exam1, T_analysis.exam2, T_analysis.exam3], 2);
% 
% T_analysis.ISC_mean_video(T_analysis.ISC_mean_dots_beginning < 0.1) = NaN;
% T_analysis.ISC_mean_video(T_analysis.ISC_mean_dots_end < 0.1) = NaN;

T_analysis.ISC_befmidterm1 = mean([T_analysis.ISC_assignment1_video, T_analysis.ISC_assignment2_video], 2, 'omitnan');
T_analysis.ISC_befmidterm2 = mean([T_analysis.ISC_assignment3_video, T_analysis.ISC_assignment4_video], 2, 'omitnan');
T_analysis.ISC_befmidterm3 = mean([T_analysis.ISC_assignment5_video, T_analysis.ISC_assignment6_video,  T_analysis.ISC_assignment7_video], 2, 'omitnan');

T_exam_repeated_measures = table();
T_exam_repeated_measures.ExamScore = reshape([T_analysis.exam1, T_analysis.exam2, T_analysis.exam3]', [], 1);
T_exam_repeated_measures.ISC = reshape([T_analysis.ISC_befmidterm1, T_analysis.ISC_befmidterm2, T_analysis.ISC_befmidterm3]', [], 1);
T_exam_repeated_measures.SubjectID = kron(T_analysis.EmplID, ones(3,1));
T_exam_repeated_measures.ExamNum = repmat((1:3)', height(T_analysis), 1);
T_exam_repeated_measures.condition = (kron(T_analysis.condition, ones(3,1)));
T_exam_repeated_measures.amotivation = (kron(T_analysis.amotivation, ones(3,1)));
T_exam_repeated_measures.intrinsic_motivation = (kron(T_analysis.condition, ones(3,1)));
T_exam_repeated_measures.extrinsic_motivation = (kron(T_analysis.condition, ones(3,1)));
T_exam_repeated_measures.DigitSpan = (kron(T_analysis.DigitSpan, ones(3,1)));
T_exam_repeated_measures.preTestScore = (kron(T_analysis.preTestScore, ones(3,1)));

T_quiz_repeated_measures = table();
T_quiz_repeated_measures.QuizScore = reshape([T.Assignment1_answers, T.Assignment2_answers, T.Assignment3_answers, T.Assignment4_answers, T.Assignment5_answers, T.Assignment6_answers, T.Assignment7_answers]', [], 1);
T_quiz_repeated_measures.ISC = reshape([T.ISC_assignment1_video, T.ISC_assignment2_video, T.ISC_assignment3_video, T.ISC_assignment4_video, T.ISC_assignment5_video, T.ISC_assignment6_video, T.ISC_assignment7_video]', [], 1);
T_quiz_repeated_measures.SubjectID = kron(T.EmplID, ones(7,1));
T_quiz_repeated_measures.QuizNum = repmat((1:7)', height(T), 1);
T_quiz_repeated_measures.condition = categorical(kron(T.condition, ones(7,1)));
T_quiz_repeated_measures.motivation = reshape([T.motivation_score_1, T.motivation_score_2, T.motivation_score_3, T.motivation_score_4, T.motivation_score_5, T.motivation_score_6, T.motivation_score_7]', [], 1);
T_quiz_repeated_measures.effort = reshape([T.effort_score_1, T.effort_score_2, T.effort_score_3, T.effort_score_4, T.effort_score_5, T.effort_score_6, T.effort_score_7]', [], 1);
T_quiz_repeated_measures.enjoyment = reshape([T.enjoyment_score_1, T.enjoyment_score_2, T.enjoyment_score_3, T.enjoyment_score_4, T.enjoyment_score_5, T.enjoyment_score_6, T.enjoyment_score_7]', [], 1);
T_quiz_repeated_measures.choice = reshape([T.choice_score_1, T.choice_score_2, T.choice_score_3, T.choice_score_4, T.choice_score_5, T.choice_score_6, T.choice_score_7]', [], 1);
T_quiz_repeated_measures.competence = reshape([T.competence_score_1, T.competence_score_2, T.competence_score_3, T.competence_score_4, T.competence_score_5, T.competence_score_6, T.competence_score_7]', [], 1);
T_quiz_repeated_measures.cognitive_load = reshape([T.cognitive_load_score_1, T.cognitive_load_score_2, T.cognitive_load_score_3, T.cognitive_load_score_4, T.cognitive_load_score_5, T.cognitive_load_score_6, T.cognitive_load_score_7]', [], 1);
T_quiz_repeated_measures.learning_value = reshape([T.learning_value_score_1, T.learning_value_score_2, T.learning_value_score_3, T.learning_value_score_4, T.learning_value_score_5, T.learning_value_score_6, T.learning_value_score_7]', [], 1);
T_quiz_repeated_measures.baseline_knowledge = reshape([T.baseline_knowledge_1, T.baseline_knowledge_2, T.baseline_knowledge_3, T.baseline_knowledge_4, T.baseline_knowledge_5, T.baseline_knowledge_6, T.baseline_knowledge_7]', [], 1);
T_quiz_repeated_measures.like_videos_assigned = reshape([T.like_videos_assigned_1, T.like_videos_assigned_2, T.like_videos_assigned_3, T.like_videos_assigned_4, T.like_videos_assigned_5, T.like_videos_assigned_6, T.like_videos_assigned_7]', [], 1);
T_quiz_repeated_measures.like_choosing_videos = reshape([T.like_choosing_videos_1, T.like_choosing_videos_2, T.like_choosing_videos_3, T.like_choosing_videos_4, T.like_choosing_videos_5, T.like_choosing_videos_6, T.like_choosing_videos_7]', [], 1);
T_quiz_repeated_measures.video = reshape([T.Assignment1_video, T.Assignment2_video, T.Assignment3_video, T.Assignment4_video, T.Assignment5_video, T.Assignment6_video, T.Assignment7_video]', [], 1);
 

T_fci = table();
T_fci.fciScore = reshape([T_analysis.preTestScore, T_analysis.postTestScore]', [], 1);
T_fci.time = repmat((0:1)', height(T_analysis), 1);
T_fci.condition = (kron(T_analysis.condition, ones(2,1)));
T_fci.SubjectID = kron(T_analysis.EmplID, ones(2,1));

T_analysis.meanMotivation = mean([T_analysis.motivation_score_1, T_analysis.motivation_score_2, T_analysis.motivation_score_3, T_analysis.motivation_score_4, T_analysis.motivation_score_5, T_analysis.motivation_score_6, T_analysis.motivation_score_7],2,'omitnan');
T_analysis.meanEffort = mean([T_analysis.effort_score_1, T_analysis.effort_score_2, T_analysis.effort_score_3, T_analysis.effort_score_4, T_analysis.effort_score_5, T_analysis.effort_score_6, T_analysis.effort_score_7], 2, 'omitnan');
T_analysis.meanEnjoyment = mean([T_analysis.enjoyment_score_1, T_analysis.enjoyment_score_2, T_analysis.enjoyment_score_3, T_analysis.enjoyment_score_4, T_analysis.enjoyment_score_5, T_analysis.enjoyment_score_6, T_analysis.enjoyment_score_7], 2, 'omitnan');
T_analysis.meanChoice = mean([T_analysis.choice_score_1, T_analysis.choice_score_2, T_analysis.choice_score_3, T_analysis.choice_score_4, T_analysis.choice_score_5, T_analysis.choice_score_6, T_analysis.choice_score_7], 2, 'omitnan');
T_analysis.meanCompetence = mean([T_analysis.competence_score_1, T_analysis.competence_score_2, T_analysis.competence_score_3, T_analysis.competence_score_4, T_analysis.competence_score_5, T_analysis.competence_score_6, T_analysis.competence_score_7], 2, 'omitnan');
T_analysis.meanCognitive_load = mean([T_analysis.cognitive_load_score_1, T_analysis.cognitive_load_score_2, T_analysis.cognitive_load_score_3, T_analysis.cognitive_load_score_4, T_analysis.cognitive_load_score_5, T_analysis.cognitive_load_score_6, T_analysis.cognitive_load_score_7], 2, 'omitnan');
T_analysis.meanLearning_value = mean([T_analysis.learning_value_score_1, T_analysis.learning_value_score_2, T_analysis.learning_value_score_3, T_analysis.learning_value_score_4, T_analysis.learning_value_score_5, T_analysis.learning_value_score_6, T_analysis.learning_value_score_7], 2, 'omitnan');
T_analysis.meanBaseline_knowledge = mean([T_analysis.baseline_knowledge_1, T_analysis.baseline_knowledge_2, T_analysis.baseline_knowledge_3, T_analysis.baseline_knowledge_4, T_analysis.baseline_knowledge_5, T_analysis.baseline_knowledge_6, T_analysis.baseline_knowledge_7], 2, 'omitnan');
T_analysis.meanLike_videos_assigned = mean([T_analysis.like_videos_assigned_1, T_analysis.like_videos_assigned_2, T_analysis.like_videos_assigned_3, T_analysis.like_videos_assigned_4, T_analysis.like_videos_assigned_5, T_analysis.like_videos_assigned_6, T_analysis.like_videos_assigned_7], 2, 'omitnan');
T_analysis.meanLike_choosing_videos = mean([T_analysis.like_choosing_videos_1, T_analysis.like_choosing_videos_2, T_analysis.like_choosing_videos_3, T_analysis.like_choosing_videos_4, T_analysis.like_choosing_videos_5, T_analysis.like_choosing_videos_6, T_analysis.like_choosing_videos_7], 2, 'omitnan');

T_analysis.Sex(20,1) = "Female";
T_analysis.Sex(7,1) = "Male";
T_analysis.Sex(9,1) = "Male";
T_analysis.Sex(39,1) = "Female";
T_analysis.Sex(56,1) = "Female";
T_analysis.Sex(74,1) = "Male";
T_analysis.Sex(85,1) = "Female";

% %%
% T = T_master_data(isnan(T_master_data.preTestScore),:);
% model_final_flakystudents = fitlme(T,'final  ~ condition')


%% Statistical Models

model_midterm = fitlme(T_exam_repeated_measures, 'ExamScore  ~ ExamNum + condition + ISC + (1|SubjectID)')
model_quiz = fitlme(T_quiz_repeated_measures, 'QuizScore  ~ condition + ISC + video + motivation  + baseline_knowledge + (1|SubjectID) + (1|QuizNum)')
model_fci = fitlme(T_fci, 'fciScore  ~ condition * time + (1|SubjectID)')

model_isc = fitlme(T_analysis,'ISC_mean_video  ~ preTestScore + condition')
model_final = fitlme(T,'final  ~ condition + preTestScore +  ISC_mean_video + amotivation + intrinsic_motivation + extrinsic_motivation + DigitSpan')
model_meanExams = fitlme(T_analysis,'meanExams  ~ preTestScore + condition + ISC_mean_video + amotivation + intrinsic_motivation + extrinsic_motivation + DigitSpan')

%%
beta0   = model_final.Coefficients.Estimate(strcmp(model_final.CoefficientNames,'(Intercept)'));
beta_c  = model_final.Coefficients.Estimate(strcmp(model_final.CoefficientNames,'condition'));
Y_adj = T_analysis.final - (T_analysis.preTestScore * model_final.Coefficients.Estimate(strcmp(model_final.CoefficientNames,'preTestScore')) + ...
          T_analysis.intrinsic_motivation* model_final.Coefficients.Estimate(strcmp(model_final.CoefficientNames,'intrinsic_motivation')) + ...
          T_analysis.extrinsic_motivation* model_final.Coefficients.Estimate(strcmp(model_final.CoefficientNames,'extrinsic_motivation')) + ...
          T_analysis.amotivation         * model_final.Coefficients.Estimate(strcmp(model_final.CoefficientNames,'amotivation')) + ...
          T_analysis.ISC_mean_video      * model_final.Coefficients.Estimate(strcmp(model_final.CoefficientNames,'ISC_mean_video')) + ...
          T_analysis.DigitSpan           * model_final.Coefficients.Estimate(strcmp(model_final.CoefficientNames,'DigitSpan')));

% Indices
idx0 = T_analysis.condition == 0; % Control
idx1 = T_analysis.condition == 1; % Intervention


figure('Color','white','Position',[200 200 200 200]); hold on;
% Scatter plots (separate calls)
scatter(T_analysis.condition(idx0), Y_adj(idx0), 36, 'filled', 'jitter','on','jitterAmount',0.05, 'MarkerFaceColor', '#4E79A7')  % blue-ish for control

scatter(T_analysis.condition(idx1), Y_adj(idx1), 36, 'filled', 'jitter','on','jitterAmount',0.05, 'MarkerFaceColor', '#DA4E6C')  % red-ish for intervention

% Expected means
y0 = beta0;
y1 = beta0 + beta_c;
plot([0 1], [y0 y1], '-k', 'LineWidth', 2)

% Formatting
xticks([0 1])
xticklabels({'Control','Intervention'})
ylabel('Score')
title('Predicted Final Exam Score')
grid on; box on;
xlim([-0.5 1.5])
ylim([0 20])


print(gcf, '../../../figures/predicted_final.png', '-dpng', '-r300')

%% dropouts

control_drpt = sum(~isnan(T(strcmp(T.Section,"BC") |  strcmp(T.Section,"BC3"),:).final)) / size(T(strcmp(T.Section,"BC") |  strcmp(T.Section,"BC3"),:),1)
treated_drpt = sum(~isnan(T(strcmp(T.Section,"BC2") |  strcmp(T.Section,"BC4"),:).final)) / size(T(strcmp(T.Section,"BC") |  strcmp(T.Section,"BC3"),:),1)

%% Cohens d'
b = model_final.Coefficients.Estimate(6); % effect of treatment
sigma = model_final.Residuals.Raw;         % residuals from model
t = model_final.Coefficients.tStat(6);
df = model_final.DFE;

% Cohen's d approximation
d = b / std(sigma,'omitnan');  

% r from t
r = sqrt(t^2 / (t^2 + df));

% r squared
r2 = r^2;


%% Model FCI
fig = figure('Color','white');
set(fig, 'PaperUnits', 'inches');
set(fig, 'PaperPosition', [0 0 3 1.5]);
tiledlayout(1,1,'TileSpacing','compact','Padding','compact');
ax1 = nexttile;
hold(ax1,'on');

control = T.condition == 0;
treated = T.condition == 1;

scatter(ones(sum(control),1)-0.2,T.preTestScore(control),36,'filled', 'jitter','on','jitterAmount',0.05,'MarkerFaceColor','#4E79A7');
scatter(2*ones(sum(control),1)-0.2,T.postTestScore(control),36,'filled', 'jitter','on','jitterAmount',0.05,'MarkerFaceColor','#4E79A7');
plot([0.8 1.8],[mean(T.preTestScore(control),'omitnan') mean(T.postTestScore(control),'omitnan')],'Color','#4E79A7','LineWidth',2);

scatter(ones(sum(treated),1)+0.2,T.preTestScore(treated),36,'filled', 'jitter','on','jitterAmount',0.05,'MarkerFaceColor','#DA4E6C');
scatter(2*ones(sum(treated),1)+0.2,T.postTestScore(treated),36,'filled', 'jitter','on','jitterAmount',0.05,'MarkerFaceColor','#DA4E6C');
plot([1.2 2.2],[mean(T.preTestScore(treated),'omitnan') mean(T.postTestScore(treated),'omitnan')],'Color','#DA4E6C','LineWidth',2);

grid on;
xlim([0.5 2.5]); ylim([-0.5, 20])
xticks([1 2]);
xticklabels({'Pre','Post'});
ylabel('Score');
title('Pre/Post Course Test Score')
legend('control','','','treated','','')
box on;
print(gcf, '../../../figures/fci_score_condition.png', '-dpng', '-r300')

%% Model Midterm
figure('Color','white','Position',[200 200 400 200]);
tiledlayout(1,2,'TileSpacing','compact','Padding','compact');

ax1 = nexttile;
hold on;
control = T_exam_repeated_measures.condition == 0;
treated = T_exam_repeated_measures.condition == 1;
scatter(T_exam_repeated_measures.ISC(control), ...
        T_exam_repeated_measures.ExamScore(control), ...
        'filled','MarkerFaceColor','blue','MarkerEdgeColor','blue'); 

scatter(T_exam_repeated_measures.ISC(treated), ...
        T_exam_repeated_measures.ExamScore(treated), ...
        'filled','MarkerFaceColor','red','MarkerEdgeColor','red');
lsline;

hold off;
xlabel('ISC');
ylabel('Exam Score');
legend({'Control','Treated','',''},'Location','best');
grid on;

ax = nexttile;
hold on;
s1 = swarmchart(T_exam_repeated_measures.condition, T_exam_repeated_measures.ExamScore, 15, 'filled');
% Means
mean_control = mean(T_exam_repeated_measures.ExamScore(T_exam_repeated_measures.condition==0),'omitnan');
mean_treated = mean(T_exam_repeated_measures.ExamScore(T_exam_repeated_measures.condition==1),'omitnan');
plot([-0.2 0.2],[mean_control mean_control],'k-','LineWidth',2);
plot([0.8 1.2],[mean_treated mean_treated],'k-','LineWidth',2);
% Formatting
xlim([-0.5 1.5]);
xticks([0 1]);
xticklabels({'Control','Treated'});
xlabel('Condition');
ylabel('Exam Score');
title('Exam Score by Condition');
grid on;

%% Model Final

figure('Color','white','Position',[200 200 900 600]);
tiledlayout(2,2,'TileSpacing','compact','Padding','compact');

ax1 = nexttile;
hold on;
control = T_analysis.condition == 0;
treated = T_analysis.condition == 1;
scatter(T_analysis.ISC_mean_video(control), ...
        T_analysis.final(control), ...
        'filled','MarkerFaceColor','red','MarkerEdgeColor','red');
scatter(T_analysis.ISC_mean_video(treated), ...
        T_analysis.final(treated), ...
        'filled','MarkerFaceColor','blue','MarkerEdgeColor','blue');
h = lsline;
set(h(1),'Color','red','LineWidth',2);
set(h(2),'Color','blue','LineWidth',2);
hold off;
xlabel('ISC');
ylabel('Final Exam Score');
legend({'Control','Treated','',''},'Location','best');
grid on;

ax1 = nexttile;
hold on;
control = T_analysis.condition == 0;
treated = T_analysis.condition == 1;
scatter(T_analysis.amotivation(control), ...
        T_analysis.final(control), ...
        'filled','MarkerFaceColor','red','MarkerEdgeColor','red');
scatter(T_analysis.amotivation(treated), ...
        T_analysis.final(treated), ...
        'filled','MarkerFaceColor','blue','MarkerEdgeColor','blue');
h = lsline;
set(h(1),'Color','red','LineWidth',2);
set(h(2),'Color','blue','LineWidth',2);
hold off;
xlabel('Amotivation');
ylabel('Final Exam Score');
legend({'Control','Treated','',''},'Location','best');
grid on;

ax1 = nexttile;
hold on;
control = T_analysis.condition == 0;
treated = T_analysis.condition == 1;
scatter(T_analysis.extrinsic_motivation(control), ...
        T_analysis.final(control), ...
        'filled','MarkerFaceColor','red','MarkerEdgeColor','red');
scatter(T_analysis.extrinsic_motivation(treated), ...
        T_analysis.final(treated), ...
        'filled','MarkerFaceColor','blue','MarkerEdgeColor','blue');
h = lsline;
set(h(1),'Color','red','LineWidth',2);
set(h(2),'Color','blue','LineWidth',2);
hold off;
xlabel('Extrinsic Motivation');
ylabel('Final Exam Score');
legend({'Control','Treated','',''},'Location','best');
grid on;

ax1 = nexttile;
hold on;
control = T_analysis.condition == 0;
treated = T_analysis.condition == 1;
scatter(T_analysis.preTestScore(control), ...
        T_analysis.final(control), ...
        'filled','MarkerFaceColor','red','MarkerEdgeColor','red');
scatter(T_analysis.preTestScore(treated), ...
        T_analysis.final(treated), ...
        'filled','MarkerFaceColor','blue','MarkerEdgeColor','blue');
h = lsline;
set(h(1),'Color','red','LineWidth',2);
set(h(2),'Color','blue','LineWidth',2);
hold off;
xlabel('Pretest Score');
ylabel('Final Exam Score');
legend({'Control','Treated','',''},'Location','best');
grid on;

%% 
T_analysis.Section = categorical(T_analysis.Section);
[p, tbl, stats] = anova1(T_analysis.final, T_analysis.Section); title('Final Exam')
[p, tbl, stats] = anova1(T_analysis.meanExams, T_analysis.Section); title('Midterm Means')
[p, tbl, stats] = anova1(T_analysis.preTestScore, T_analysis.Section); title('Pre test')

%%
figure(1)
ax1 = gca; 
hold(ax1,'on')
% Section indices
idx_sec1 = T.Section == "BC" | T.Section == "BC3"; 
idx_sec2 = T.Section == "BC2" | T.Section == "BC4"; 
% Scores
scores_sec1 = T.final(idx_sec1); 
scores_sec2 = T.final(idx_sec2); 
% Means
mean_sec1 = mean(scores_sec1,'omitnan'); 
mean_sec2 = mean(scores_sec2,'omitnan'); 
% Swarm plots
jitter = 0.6;
s = swarmchart(1*ones(size(scores_sec1)), scores_sec1,'filled'); s.XJitterWidth = jitter;
s = swarmchart(2*ones(size(scores_sec2)), scores_sec2,'filled'); s.XJitterWidth = jitter;
% Mean lines
plot([0.75 1.25],[mean_sec1 mean_sec1],'k-','LineWidth',2);
plot([1.75 2.25],[mean_sec2 mean_sec2],'k-','LineWidth',2);
% Axes formatting
set(ax1,'XTick',1:4,'XTickLabel',{'control','treated'})
xlabel('Section')
ylabel('Score')
title('Final Exam')
box on

%%

figure(4); hold on;

% Condition indices, ignore NaNs
cond1_idx = T_analysis.condition == 0 & ~isnan(T_analysis.final) & ~isnan(T_analysis.ISC_mean_video);
cond2_idx = T_analysis.condition == 1 & ~isnan(T_analysis.final) & ~isnan(T_analysis.ISC_mean_video);

% Scatter plots
scatter(T_analysis.final(cond1_idx), T_analysis.ISC_mean_video(cond1_idx), 'b', 'filled');
scatter(T_analysis.final(cond2_idx), T_analysis.ISC_mean_video(cond2_idx), 'r', 'filled');

% Fit regression line for Condition 1 if enough points
if sum(cond1_idx) >= 2
    p1 = polyfit(T_analysis.final(cond1_idx), T_analysis.ISC_mean_video(cond1_idx), 1);
    x1 = linspace(min(T_analysis.final(cond1_idx)), max(T_analysis.final(cond1_idx)), 100);
    y1 = polyval(p1, x1);
    plot(x1, y1, 'b-', 'LineWidth', 1.5);
end

% Fit regression line for Condition 2 if enough points
if sum(cond2_idx) >= 2
    p2 = polyfit(T_analysis.final(cond2_idx), T_analysis.ISC_mean_video(cond2_idx), 1);
    x2 = linspace(min(T_analysis.final(cond2_idx)), max(T_analysis.final(cond2_idx)), 100);
    y2 = polyval(p2, x2);
    plot(x2, y2, 'r-', 'LineWidth', 1.5);
end

% Labels & legend
xlabel('Final Grade');
ylabel('ISC Mean Video');
legend('Control','Treated','Location','best');
title('ISC Mean Video vs Final Grade by Condition');

hold off;

%%
figure(4); hold on;

% Condition indices, ignore NaNs
cond1_idx = T_analysis.condition == 0 & ~isnan(T_analysis.final) & ~isnan(T_analysis.ISC_mean_video);
cond2_idx = T_analysis.condition == 1 & ~isnan(T_analysis.final) & ~isnan(T_analysis.ISC_mean_video);

% Scatter plots
scatter(T_analysis.final(cond1_idx), T_analysis.ISC_mean_video(cond1_idx), 'b', 'filled');
scatter(T_analysis.final(cond2_idx), T_analysis.ISC_mean_video(cond2_idx), 'r', 'filled');

% Fit regression line for Condition 1 if enough points
if sum(cond1_idx) >= 2
    p1 = polyfit(T_analysis.final(cond1_idx), T_analysis.ISC_mean_video(cond1_idx), 1);
    x1 = linspace(min(T_analysis.final(cond1_idx)), max(T_analysis.final(cond1_idx)), 100);
    y1 = polyval(p1, x1);
    plot(x1, y1, 'b-', 'LineWidth', 1.5);
end

% Fit regression line for Condition 2 if enough points
if sum(cond2_idx) >= 2
    p2 = polyfit(T_analysis.final(cond2_idx), T_analysis.ISC_mean_video(cond2_idx), 1);
    x2 = linspace(min(T_analysis.final(cond2_idx)), max(T_analysis.final(cond2_idx)), 100);
    y2 = polyval(p2, x2);
    plot(x2, y2, 'r-', 'LineWidth', 1.5);
end

% Labels & legend
xlabel('Final Score');
ylabel('ISC Mean Video');
legend('Control','Treated','Location','best');
title('ISC Mean Video vs Final Score by Condition');

hold off;

%%

exams = {'exam1','exam2','exam3'}; % columns to plot
conditions = [0 1]; % Control = 0, Treated = 1
colors = {'b','r'}; % colors for the two conditions
labels = {'Control','','Treated',''};

figure(5);
for k = 1:length(exams)
    subplot(1,3,k); hold on;
    
    % Current exam scores
    examScores = T_analysis.(exams{k});
    
    for c = 1:length(conditions)
        cond_idx = T_analysis.condition == conditions(c) & ~isnan(examScores) & ~isnan(T_analysis.ISC_mean_video);
        
        % Scatter
        scatter(examScores(cond_idx), T_analysis.ISC_mean_video(cond_idx), 36, colors{c}, 'filled');
        
        % Regression line if enough points
        if sum(cond_idx) >= 2
            p = polyfit(examScores(cond_idx), T_analysis.ISC_mean_video(cond_idx), 1);
            x = linspace(min(examScores(cond_idx)), max(examScores(cond_idx)), 100);
            y = polyval(p, x);
            plot(x, y, [colors{c} '-'], 'LineWidth', 1.5);
        end
    end
    
    xlabel([exams{k} ' Score']);
    ylabel('ISC Mean Video');
    title([upper(exams{k}(1)) exams{k}(2:end) ' vs ISC']);
    if k == 1
        legend(labels,'Location','best');
    end
    hold off;
end

%%
figure(6);
% Make sure condition is numeric/categorical

figure;
boxplot(T_analysis.final, T_analysis.condition, ...
    'Labels', {'Control','Treated'}, 'Colors', 'kr', 'Whisker', 1.5);

xlabel('Condition');
ylabel('Final Score');
title('Final Score by Condition');
grid on;

%%
conditions = {'0','1'};      % Categorical labels as strings
colors = {'b','r'};          % Blue = Control, Red = Treated
labels = {'Control','','Treated',''};

figure;

for n = 1:7
    subplot(2,4,n); hold on; % 2 rows x 4 cols layout
    assignment_col = ['Assignment' num2str(n) '_answers'];
    motivation_col = ['motivation_score_' num2str(n)];
    
    for c = 1:length(conditions)
        % Indices for current condition, ignoring NaNs
        cond_idx = T_analysis.condition == conditions{c} & ...
                   ~isnan(T_analysis.(motivation_col)) & ...
                   ~isnan(T_analysis.(assignment_col));
               
        % Scatter plot
        scatter(T_analysis.(motivation_col)(cond_idx), ...
                T_analysis.(assignment_col)(cond_idx), 50, colors{c}, 'filled');
        
        % Regression line if enough points
        if sum(cond_idx) >= 2
            p = polyfit(T_analysis.(motivation_col)(cond_idx), ...
                        T_analysis.(assignment_col)(cond_idx), 1);
            x = linspace(min(T_analysis.(motivation_col)(cond_idx)), ...
                         max(T_analysis.(motivation_col)(cond_idx)), 100);
            y = polyval(p, x);
            plot(x, y, [colors{c} '-'], 'LineWidth', 1.5);
        end
    end
    
    ylabel(['Assignment ' num2str(n) ' Answers']);
    xlabel(['Motivation Score ' num2str(n)]);
    title(['Assignment ' num2str(n)]);
    
    if n == 1
        legend(labels,'Location','best');
    end
    
    hold off;
end

sgtitle('Motivation vs Assignment Answers by Condition'); % Overall title

% %% Imput data
% % Ensemble-based Multiple Imputation using fitrensemble
% % Melanie-style version for behavioral data
% 
% rng(123); % Reproducibility
% % Select variables to impute + use as predictors
% vars = {'final','amotivation', 'ISC_mean_video','DigitSpan','extrinsic_motivation','intrinsic_motivation'};
% T = T_analysis(:,vars);
% X = table2array(T);
% [n,p] = size(X);
% % Settings
% m = 20;          % number of imputations
% nIter = 10;      % MICE iterations
% noiseFrac = 0.05; % amount of stochastic noise
% % Initialize missing values with column medians
% X0 = X;
% for j = 1:p
%     idx = isnan(X0(:,j));
%     X0(idx,j) = median(X0(~idx,j),1);
% end
% % Storage
% Ximp = cell(m,1);
% % Multiple Imputation Loop
% for k = 1:m
%     Xk = X0;
%     for iter = 1:nIter
%         for j = 1:p
%             miss = isnan(X(:,j));
%             if ~any(miss)
%                 continue
%             end
%             % Predictors = all other variables
%             pred = setdiff(1:p,j);
% 
%             % Training data
%             Xtrain = Xk(~miss,pred);
%             ytrain = X(~miss,j);
% 
%             % Test data
%             Xtest = Xk(miss,pred);
% 
%             % Train ensemble regressor
%             mdl = fitrensemble(Xtrain,ytrain, 'Method','Bag', 'NumLearningCycles',100, 'Learners','tree');
% 
%             % Predict missing
%             yhat = predict(mdl,Xtest);
% 
%             % Add stochastic noise
%             resid = ytrain - predict(mdl,Xtrain);
%             sigma = std(resid);
% 
%             yhat = yhat + sigma*noiseFrac*randn(size(yhat));
% 
%             % Replace
%             Xk(miss,j) = yhat;
%         end
%     end
%     Ximp{k} = Xk;
% end
% k = 4;   % choose first imputation
% T_imp_small = array2table(Ximp{k}, 'VariableNames', vars);
% 
% T_full_imp = T_analysis;   % copy original
% for j = 1:length(vars)
%     v = vars{j};
%     miss = isnan(T_full_imp.(v));
%     T_full_imp.(v)(miss) = T_imp_small.(v)(miss);
% end
% T_analysis = T_full_imp;
