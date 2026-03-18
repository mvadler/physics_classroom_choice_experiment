clc;
clear all;
close all;

addpath('./')

% parameters
resultsDir = '../../data/results/';
studyIDs = {'1613'};


%% PRETEST

studyIDs = {'1613'};

% filter participants
warning off; % Warning: Column headers from the file were modified to make them valid MATLAB identifiers
T_master_data = filter_participants_classroom(resultsDir, studyIDs);

% load data
[T_master_data,T_demographics] = load_demographics_classroom(resultsDir, studyIDs, T_master_data);
T_cognitive = load_cognitive_data_classroom(resultsDir, studyIDs, T_master_data); 
T_pretest = load_pretest_classroom(resultsDir, studyIDs, T_master_data);
%T_posttest = load_posttest(resultsDir, studyIDs, conditions, videos, T_master_data);
warning on;

%T_posttest.totalCorrect = total_correct_answers(T_posttest);
T_pretest.totalCorrect = total_correct_answers(T_pretest);

[found, loc] = ismember(T_master_data.user_id, T_pretest.user_id);
T_master_data.preTestScore(found) = T_pretest.totalCorrect(loc(found));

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

%% 1st ASSIGNMENT

studyIDs = {'1669','1670','1671','1672','1673','1674'};%

T_master_data.Assignment1_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_1] = load_assignment(resultsDir, studyIDs, T_master_data,1);


%% 2st ASSIGNMENT

studyIDs = {'1675','1676','1677','1682','1680','1681'};%

T_master_data.Assignment2_answers = NaN(height(T_master_data),1);
[T_master_data, T_answers_2] = load_assignment(resultsDir, studyIDs, T_master_data,2);

%%
[mean(T_master_data.pretest(strcmp(T_master_data.condition,'control'))), mean(T_master_data.posttest(strcmp(T_master_data.condition,'control')))]
[mean(T_master_data.pretest(strcmp(T_master_data.condition,'intervention'))), mean(T_master_data.posttest(strcmp(T_master_data.condition,'intervention')))]

model = 'posttest  ~ pretest + motivation + video + condition'

fitlme(model, T_master_data)

%%
% Save master CSV
masterCSV = fullfile(resultsDir, 'all_answers_master_classroom.csv');
writetable(allData, masterCSV);
fprintf('All trials loaded and saved to %s\n', masterCSV);

%% create master table

% Step 2: Extract only the needed variables
T_pre_small = T_pretest(:, {'unique_id','user_id','study_id','totalCorrect'});
T_post_small = T_posttest(:, {'unique_id','totalCorrect'});
T_demo_small = T_demographics(:, {'unique_id','user_id','study_id','Age','Sex'}); 
% (or whichever demographics you want)

% Step 3: Build master table
T_master = T_demo_small;

% Add pretest scores
[~,loc] = ismember(T_master.unique_id, T_pre_small.unique_id);
T_master.totalCorrect_pretest = T_pre_small.totalCorrect(loc);

% Add posttest scores
[~,loc] = ismember(T_master.unique_id, T_post_small.unique_id);
T_master.totalCorrect_posttest = T_post_small.totalCorrect(loc);Z



%%
cacheFile = fullfile(resultsDir, 'cached_landmarks.mat');  % your saved version

% === LOAD FROM CACHE IF IT EXISTS ===
if exist(cacheFile, 'file')
    fprintf('Loading cached landmarks from %s...\n', cacheFile);
    load(cacheFile, 'T_landmarks', 'T_blendshapes');  % loads saved variables
else
    folderInfo = dir(resultsDir);
    isSubFolder = [folderInfo.isdir] & ~ismember({folderInfo.name}, {'.', '..'});
    subfolders = folderInfo(isSubFolder);

    if isempty(subfolders)
        error('No subfolders found in %s.', resultsDir);
    end

    % Find latest subfolder (or use fixed name)
    [~, latestIdx] = max([subfolders.datenum]);

    study_ids_to_analyze = ['1540'; '1541'; '1542'];
    valid_user_ids = valid_user_ids(ismember(subfolders.name, study_ids_to_analyze));
    
    latestFolderName = subfolders(latestIdx).name; % '1540'
    latestFolderPath = fullfile(resultsDir, latestFolderName);

    % Read data
    T_video_events = readtable([latestFolderPath, '\video_events.csv']);
    T_data_points = readtable([latestFolderPath, '\data_points.csv']);

    % Match valid IDs
    valid_ids = intersect(unique(T_data_points.user_id), unique(T_video_events.user_id));
    unique_ids = valid_ids;

    % Locate landmark files
    landmarkFolder = fullfile(latestFolderPath, 'face_landmark');
    fileList = dir(fullfile(landmarkFolder, '*uncompressed.json'));

    % Extract user IDs from file names
    file_user_ids = cellfun(@(name) sscanf(name, '%*[^_]_%d_'), {fileList.name});
    valid_user_ids = intersect(string(unique(T_data_points.user_id)), string(unique(T_video_events.user_id)));
    is_valid_file = ismember(string(file_user_ids), valid_user_ids);
    filtered_fileList = fileList(is_valid_file);
    filtered_user_ids = file_user_ids(is_valid_file);

    % Process all files
    T_landmarks = {};
    T_blendshapes = {};
    for k = 1:length(filtered_fileList)
        current_id = filtered_user_ids(k);
        full_path = fullfile(filtered_fileList(k).folder, filtered_fileList(k).name);

        try
            [T_landmarks_sub, T_blendshapes_sub] = loadMediapipeFaceData( ...
                full_path, ...
                T_video_events(T_video_events.user_id == current_id, :), ...
                T_data_points(T_data_points.user_id == current_id, :) ...
            );

            T_landmarks{k,1} = T_landmarks_sub;
            T_blendshapes{k,1} = T_blendshapes_sub;

        catch ME
            warning('Error processing file for user %s: %s', current_id, ME.message);
            T_landmarks{k,1} = [];
            T_blendshapes{k,1} = [];
        end
    end

    % === SAVE TO CACHE ===
    fprintf('Saving landmarks to cache file: %s\n', cacheFile);
    save(cacheFile, 'T_landmarks', 'T_blendshapes', '-v7.3');  % use -v7.3 if large
end


%% Pre processing
% Parameters
videoDuration = 5.48 * 60;       % 5.48 minutes in seconds = 328.8
targetFs = 200;                  % Hz
targetLength = round(videoDuration * targetFs);  % = 65760 samples
visualize = false;               % Set to true to plot signals for checking

% Output container
%T_landmarks_resampled = cell(size(T_landmarks));

for iParticipant = 1:length(T_landmarks)
    % Extract original data
    T = T_landmarks{iParticipant,1};
    timeVec = T.x.timestamp_s;               % Time in seconds
    T_x = T.x;
    T_y = T.y;
    Fs = T.Fs;

    % Step 1: Define alignment window (from end time backwards)
    endTime = timeVec(end);
    startTime = endTime - videoDuration;
    idx = find(timeVec >= startTime & timeVec <= endTime);

    % Skip if not enough data
    if length(idx) < 10
        warning('Participant %d has insufficient data. Skipping.', iParticipant);
        continue;
    end

    % Extract aligned portion
    aligned_time = timeVec(idx);
    x_cut = table2array(T_x(idx, :));
    y_cut = table2array(T_y(idx, :));

    % Initialize resampled output
    numLandmarks = 10;
    x_resampled_all = nan(targetLength, numLandmarks);
    y_resampled_all = nan(targetLength, numLandmarks);
    new_time = linspace(startTime, endTime, targetLength);  % target uniform time base

    % Step 2: Filter + interpolate each landmark
    for iLandmark = 468:476 % pupils only
        x = x_cut(:, iLandmark);
        y = y_cut(:, iLandmark);

        % Filtering (optional)
        Fc = 5; order = 4;
        Wn = Fc / (Fs / 2);
        [b, a] = butter(order, Wn);
        x_filt = filtfilt(b, a, x);
        y_filt = filtfilt(b, a, y);

        x_filt_interp = interp1(aligned_time, x_filt, new_time, 'linear', 'extrap');
        y_filt_interp = interp1(aligned_time, y_filt, new_time, 'linear', 'extrap');

        % Interpolate to 200 Hz uniform time grid
        x_interp = interp1(aligned_time, x_filt, new_time, 'linear', 'extrap');
        y_interp = interp1(aligned_time, y_filt, new_time, 'linear', 'extrap');

        x_resampled_all(:, iLandmark-467) = x_interp(:);
        y_resampled_all(:, iLandmark-467) = y_interp(:);

        % Optional visualization
        if visualize
            figure;
            subplot(2,1,1);
            plot(new_time, x_filt_interp, 'b'); hold on;
            plot(new_time, x_interp, 'r'); title(['X Landmark ' num2str(iLandmark)]);
            legend('Filtered', 'Interpolated');

            subplot(2,1,2);
            plot(new_time, y_filt_interp, 'b'); hold on;
            plot(new_time, y_interp, 'r'); title(['Y Landmark ' num2str(iLandmark)]);
            legend('Filtered', 'Interpolated');
        end
    end

    % Step 3: Save resampled data into new structure
    %T_landmarks_resampled{iParticipant} = T;
    T_landmarks_resampled{iParticipant,1}.x = array2table(x_resampled_all);
    T_landmarks_resampled{iParticipant,1}.y = array2table(y_resampled_all);
    T_landmarks_resampled{iParticipant,1}.time = new_time;    
    T_landmarks_resampled{iParticipant,1}.Fs = targetFs;
    T_landmarks_resampled{iParticipant,1}.time = new_time(:);  % make sure it's a column vector
end

%% Compute Intersubject Correlation

% Store ISC values
ISC_x = nan(numLandmarks, 1);
ISC_y = nan(numLandmarks, 1);

for iLandmark = 1:numLandmarks
    % Collect data for all participants for this landmark
    X_mat = nan(targetLength, numLandmarks);
    Y_mat = nan(targetLength, numLandmarks);

    for iP = 1:length(T_landmarks_resampled)
        if isempty(T_landmarks_resampled{iP})
            continue;
        end
        try
            X_mat(:, iP) = table2array(T_landmarks_resampled{iP}.x(:, iLandmark));
            Y_mat(:, iP) = table2array(T_landmarks_resampled{iP}.y(:, iLandmark));
        catch
            warning("Skipping participant %d due to inconsistent data.", iP);
        end
    end

    % Remove columns with all NaNs
    validCols = all(~isnan(X_mat));
    X_mat = X_mat(:, validCols);
    Y_mat = Y_mat(:, validCols);

    % Skip if too few valid participants
    if size(X_mat, 2) < 2
        continue;
    end

    % === Use your function ===
    [ISC_per_x, ~] = persubjectISCeye(X_mat);
    [ISC_per_y, ~] = persubjectISCeye(Y_mat);

    ISC_x(iLandmark) = mean(ISC_per_x, 'omitnan');
    ISC_y(iLandmark) = mean(ISC_per_y, 'omitnan');
end

% Global mean ISC
ISC_x_mean = mean(ISC_x, 'omitnan');
ISC_y_mean = mean(ISC_y, 'omitnan');
ISC_overall = mean([ISC_x_mean, ISC_y_mean]);

% Display
fprintf('Mean ISC (X): %.4f\n', ISC_x_mean);
fprintf('Mean ISC (Y): %.4f\n', ISC_y_mean);
fprintf('Overall ISC (XY avg): %.4f\n', ISC_overall);

% Optional: Save ISC results
ISC_results.ISC_x = ISC_x;
ISC_results.ISC_y = ISC_y;
ISC_results.mean_x = ISC_x_mean;
ISC_results.mean_y = ISC_y_mean;
ISC_results.overall = ISC_overall;

save('ISC_results.mat', 'ISC_results');


% %% Plot imagesc for X and Y
% figure;
% subplot(2,1,1);
% imagesc((0:max_len-1)/targetFs, 1:length(all_x), X_mat);
% colorbar; xlabel('Time (s)'); ylabel('Participant');
% title('X vs Time');
% axis tight;
% 
% subplot(2,1,2);
% imagesc((0:max_len-1)/targetFs, 1:length(all_y), Y_mat);
% colorbar; xlabel('Time (s)'); ylabel('Participant');
% title('Y vs Time');
% axis tight;
% 
% for iParticipant = 1:length(T_landmarks)
% 
%         figure(1)
%         subplot(2,1,1); plot((T_landmarks{iParticipant}.x.timestamp_s - T_landmarks{iParticipant}.x.timestamp_s(1))/60, T_landmarks{iParticipant}.x{:, 2}); ylabel('X'); xlabel('time (min)'); hold on
%         title(['Landmark ' num2str(iLandmark)])
%         subplot(2,1,2); plot((T_landmarks{iParticipant}.x.timestamp_s - T_landmarks{iParticipant}.x.timestamp_s(1))/60, T_landmarks{iParticipant}.y{:, 2}); ylabel('Y'); xlabel('time (min)'); hold on;
%         pause(0.5)
%         legend('1','2','3','4')
% end

% %% Plot landmarks and blendshapes
% 
% % Define facial regions and associated colors
% regions = {'eye', 'brow', 'cheek', 'nose', 'mouth', 'jaw'};
% colors  = {'Gold', 'Green', 'Blue', 'Red', 'Teal', 'DeepPink'};
% 
% % Initialize cell arrays
% nRegions = size(regions,2);
% idx_region = cell(nRegions, 1);
% idx_plot = cell(nRegions, 1);
% blendshapes_sorted = cell(nRegions, 1);
% Nblendshapes = size(T_blendshapes{1,1},2);
% Nframes = size(T_landmarks{1,1}.x,1);
% 
% % Group blendshapes by facial region
% plot_idx_start = 1;
% for iRegion = 1:nRegions
%     % Find blendshapes containing region keyword
%     blendshapes = T_blendshapes{1,1}.Properties.VariableNames(2:end);
%     idx_region{iRegion} = find(contains(blendshapes, regions{iRegion}));
% 
%     % Define x-axis positions for plotting
%     nCurrent = size(idx_region{iRegion},2);
%     idx_plot{iRegion} = plot_idx_start : (plot_idx_start + nCurrent - 1);
%     plot_idx_start = idx_plot{iRegion}(end) + 1;
% 
%     % Store ordered blendshape names
%     blendshapes_sorted{iRegion} = blendshapes(idx_region{iRegion})';
% end
% 
% % Flatten list of blendshapes in sorted order
% blendshapes_sorted = cat(1,blendshapes_sorted{:});

% % Animated Facial Landmarks and Blendshape Visualization
% figure('Units', 'inches', 'Position', [1 1 15 5]);  % Create figure window
% 
% for iFrame = 1:Nframes
%     tic;
% 
%     % Calculate time step and sampling frequency
%     if iFrame < Nframes
%         Ts = abs(T_blendshapes{1,1}.timestamp_s(iFrame + 1) - T_blendshapes{1,1}.timestamp_s(iFrame)) / 1000;
%     else
%         Ts = 50 / 1000;  % Assume 50 ms for last frame
%     end
%     fs = 1 / Ts;
% 
%     % Plot facial landmarks
%     subplot(1, 3, 1);
%     x_vals = -table2array(T_landmarks{1,1}.x(iFrame, 2:end));
%     y_vals = -table2array(T_landmarks{1,1}.y(iFrame, 2:end));
%     plot(x_vals, y_vals, '.', 'MarkerSize', 10);
%     %xlim([-0.8, -0.35]);
%     %ylim([-1.0, -0.35]);
%     xlabel('X axis');
%     ylabel('Y axis');
%     title(sprintf('Landmarks (fs = %.2f Hz)', fs));
%     axis equal;
%     box on;
% 
%     % Plot blendshapes as grouped bars
%     subplot(1, 3, 2:3);
%     cla;  % Clear previous bars
%     hold on;
%     for iRegion = 1:length(regions)
%         b(iRegion) = bar(...
%             idx_plot{iRegion}, ...
%             table2array(T_blendshapes{1,1}(iFrame, idx_region{iRegion} + 1)), ...
%             'FaceColor', rgb(colors{iRegion}) ...
%         );
%     end
%     hold off;
% 
%     set(gca, 'XTick', 1:Nblendshapes);
%     set(gca, 'XTickLabel', blendshapes_sorted);
%     set(gca, 'TickLength', [0 0]);
%     legend(b, regions, 'Location', 'eastoutside');
%     title('Blendshapes');
%     ylabel('Score');
%     xtickangle(45);  % Optional: Rotate labels if too long
% 
%     drawnow;
% 
%     % Maintain real-time playback rate
%     elapsed = toc;
%     pause_time = Ts - elapsed;
%     if pause_time > 0
%         pause(pause_time/10);
%     end
% end


% %% Affine transform
% obj = readObj('/face_model_with_iris.obj');
% X_can = obj.v(:,:);
% idx_include = 1 + [10,  338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288,...
%     58,  132, 93,  234, 127, 162, 21,  54,  103, 67,  109 , 68,...
%     104, 69,197,195,5, 108, 151,299,333,298,301,71,4,337];
% 
% 
% totalParticipants = size(T_landmarks,2);
% for iParticipant = 1:totalParticipants
%     predict_X = [];
%     for iSample = 1:size(T_landmarks{iParticipant}.x,1)
%         try
%             X = [table2array(T_landmarks{iParticipant}.x(iSample,2:end))' table2array(T_landmarks{iParticipant}.y(iSample,2:end))'  table2array(T_landmarks{iParticipant}.z(iSample,2:end))' ];
%         catch
%             1
%         end
% 
%         [X_at,R] = faceAffineTransform(X, X_can, idx_include);
%         predict_X(iSample,:) = [X_at(469:end,1)', X_at(469:end,2)', reshape(R,1,12)];
% 
%         faceData(:,:,iSample, iParticipant) = X_at;
%         %plot(X_at(:,1)', X_at(:,2)', '.')
%         %pause(0.05)
%     end
% end
% 
% x = squeeze(faceData(469,1,:));
% y = squeeze(faceData(469,2,:));
% [rho, pval] = corr(x, y)
% 
% writematrix(predict_X, '../data/iris_matrix.csv');
% 
% 
% % deberia tmb guardar el Fs de cada uno para buscar el mean y poder
% % resample