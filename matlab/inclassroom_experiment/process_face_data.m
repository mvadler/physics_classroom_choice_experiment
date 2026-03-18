function [dots_start_data, dots_end_data, video_data] = process_face_data(T_master_data, resultsDir, T_video_duration, X_can, studyIDs)

    nParticipants = size(T_master_data,1);

    dots_start_data = cell(nParticipants,1);
    dots_end_data   = cell(nParticipants,1);
    video_data      = cell(nParticipants,1);

    % Loop over the 6 studies of this assignment
    for i = 1:numel(studyIDs)

        studyID = str2double(studyIDs{i});
        fprintf('Processing study %d\n', studyID);

        studyFolderPath = fullfile(resultsDir, num2str(studyID));

        % Load demographics (EMPLID <-> user_id)
        T_demographics = readtable(fullfile(studyFolderPath, 'data_points.csv'));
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

        % Load shared tables once
        T_video_events_all = readtable(fullfile(studyFolderPath, 'video_events.csv'));
        T_data_points_all = readtable(fullfile(studyFolderPath, 'data_points.csv'));

        videoDuration = T_video_duration.Duration(T_video_duration.Study_id == studyID);

        for p = 1:height(T_demo)
            emplid = str2double(T_demo.value{p});
            userID = T_demo.user_id(p);
            participant_idx = find(T_master_data.EmplID == emplid);
            
            if isempty(participant_idx)
                continue;
            end
            try
                T_video_events = T_video_events_all( ...
                    T_video_events_all.user_id == userID, :);

                if isempty(T_video_events)
                    dots_start_data{participant_idx} = 0;
                    dots_end_data{participant_idx}   = 0;
                    video_data{participant_idx}      = 0;
                    continue;
                end

                T_data_points = T_data_points_all( ...
                    T_data_points_all.user_id == userID, :);

                landmarkFile = fullfile( ...
                    studyFolderPath, 'face_landmark', ...
                    sprintf('%d_%d_face_landmark_uncompressed.json', ...
                    studyID, userID));

                [T_x, T_y, Fs] = loadMediapipeFaceData( ...
                    landmarkFile, T_video_events, T_data_points);

                idx_include = 1 + [ ...
                    10,338,297,332,284,251,389,356,454,323,361,288,...
                    58,132,93,234,127,162,21,54,103,67,109,68,...
                    104,69,197,195,5,108,151,299,333,298,301,71,4,337];

                [x, y, time] = resample(videoDuration, T_x, T_y, Fs, 100);
                [x, y] = applyAffine(x, y, X_can, idx_include);

                dotLength = 15;
                time = time - time(1);

                idx_begin = time <= dotLength;
                idx_end   = time >= (videoDuration - dotLength);
                idx_video = ~idx_begin & ~idx_end;

                dots_start_data{participant_idx} = ...
                    cat(3, x(idx_begin,469:478), y(idx_begin,469:478));
                dots_end_data{participant_idx} = ...
                    cat(3, x(idx_end,469:478), y(idx_end,469:478));
                video_data{participant_idx} = ...
                    cat(3, x(idx_video,469:478), y(idx_video,469:478));

            catch
                dots_start_data{participant_idx} = 0;
                dots_end_data{participant_idx}   = 0;
                video_data{participant_idx}      = 0;
            end
        end
    end
end
