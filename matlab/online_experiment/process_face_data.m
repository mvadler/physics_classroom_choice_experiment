function [dots_start_data, dots_end_data, video_data, dots_start_blend, dots_end_blend, video_blend] = ...
          process_face_data(T_master_data, resultsDir, T_video_duration, X_can)

    numParticipants = size(T_master_data, 1);
    dots_start_data  = cell(numParticipants, 1);
    dots_end_data    = cell(numParticipants, 1);
    video_data       = cell(numParticipants, 1);
    dots_start_blend = cell(numParticipants, 1);
    dots_end_blend   = cell(numParticipants, 1);
    video_blend      = cell(numParticipants, 1);

    Fs_high = 50;
    Fs_low  = 8;
    [p, q]  = rat(Fs_low / Fs_high);   % p=4, q=25 -> 8/50

    for s = 1:numParticipants
        userID  = T_master_data.user_id(s);
        studyID = T_master_data.study_id(s);
        fprintf('Processing participant %d of %d \n', s, numParticipants);

        studyFolderPath = fullfile(resultsDir, num2str(studyID));
        videoDuration   = T_video_duration.duration(T_video_duration.study == studyID);

        T_video_events = readtable(fullfile(studyFolderPath, 'video_events.csv'));
        T_video_events = T_video_events(T_video_events.user_id == userID, :);
        T_data_points  = readtable(fullfile(studyFolderPath, 'data_points.csv'));
        T_data_points  = T_data_points(T_data_points.user_id == userID, :);

        try
            landmarkFolder = fullfile(studyFolderPath, 'face_landmark', ...
                sprintf('%s_%s_face_landmark_uncompressed.json', num2str(studyID), num2str(userID)));

            [T_x, T_y, Fs, T_blendshapes_all] = loadMediapipeFaceData( ...
                landmarkFolder, T_video_events, T_data_points);
            clear T_data_points

            idx_include = 1 + [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, ...
                                58, 132,  93, 234, 127, 162,  21,  54, 103,  67, 109,  68, ...
                               104,  69, 197, 195,   5, 108, 151, 299, 333, 298, 301,  71, 4, 337];

            % --- Landmarks: resample → affine → segment → downsample -----
            [x, y, time] = resampleLandmarks(videoDuration, T_x, T_y, Fs, Fs_high);
            clear T_x T_y

            [x, y] = applyAffine(x, y, X_can, idx_include);

            dotLength = 15;
            time = time - time(1);

            idx_begin = time >= 0         & time <= dotLength;
            idx_video = time >= dotLength & time <= (videoDuration - dotLength);
            idx_end   = time >= (videoDuration - dotLength) & time <= videoDuration;

            cols = 468:477;
            dots_start_data{s} = cat(3, resample(x(idx_begin, cols), p, q), ...
                                        resample(y(idx_begin, cols), p, q));
            dots_end_data{s}   = cat(3, resample(x(idx_end,   cols), p, q), ...
                                        resample(y(idx_end,   cols), p, q));
            video_data{s}      = cat(3, resample(x(idx_video, cols), p, q), ...
                                        resample(y(idx_video, cols), p, q));
            clear x y idx_begin idx_video idx_end time

            % --- Blendshapes: resample → segment → downsample ------------
            if isstruct(T_blendshapes_all)
                % Stack the three segments back into one table for clean resampling
                T_blend = [T_blendshapes_all.beginningDots.data; ...
                           T_blendshapes_all.main.data; ...
                           T_blendshapes_all.endDots.data];

                % Sort by time just in case
                [~, idx_sort] = sort(T_blend.timestamp_s);
                T_blend = T_blend(idx_sort, :);

                blend_time = T_blend.timestamp_s;
                blend_vals = T_blend{:, 2:end};   % numeric matrix, drop timestamp col
                Fs_blend   = T_blendshapes_all.main.Fs;

                % Resample to Fs_high on a uniform grid
                t_uniform  = (blend_time(1) : 1/Fs_high : blend_time(end))';
                blend_up   = interp1(blend_time, blend_vals, t_uniform, 'linear');
                t_uniform  = t_uniform - t_uniform(1);   % zero-base

                % Segment
                ib = t_uniform >= 0         & t_uniform <= dotLength;
                iv = t_uniform >= dotLength & t_uniform <= (videoDuration - dotLength);
                ie = t_uniform >= (videoDuration - dotLength) & t_uniform <= videoDuration;

                % Downsample to Fs_low
                dots_start_blend{s} = resample(blend_up(ib, :), p, q);
                video_blend{s}      = resample(blend_up(iv, :), p, q);
                dots_end_blend{s}   = resample(blend_up(ie, :), p, q);
            else
                dots_start_blend{s} = 0;
                video_blend{s}      = 0;
                dots_end_blend{s}   = 0;
            end

        catch err
            fprintf('  ERROR: %s\n', err.message);
            dots_start_data{s}  = 0;  dots_end_data{s}  = 0;  video_data{s}  = 0;
            dots_start_blend{s} = 0;  dots_end_blend{s} = 0;  video_blend{s} = 0;
        end
    end
end