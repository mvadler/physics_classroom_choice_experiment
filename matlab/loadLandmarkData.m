function [T_landmarks, T_blendshapes] = loadLandmarkData(resultsDir, cacheFile)
    if exist(cacheFile, 'file')
        fprintf('Loading cached landmarks from %s...\n', cacheFile);
        load(cacheFile, 'T_landmarks', 'T_blendshapes');
    else
        folderInfo = dir(resultsDir);
        isSubFolder = [folderInfo.isdir] & ~ismember({folderInfo.name}, {'.', '..'});
        subfolders = folderInfo(isSubFolder);

        if isempty(subfolders)
            error('No subfolders found in %s.', resultsDir);
        end

        [~, latestIdx] = max([subfolders.datenum]);
        latestFolderName = subfolders(latestIdx).name;
        latestFolderPath = fullfile(resultsDir, latestFolderName);

        T_video_events = readtable(fullfile(latestFolderPath, 'video_events.csv'));
        T_data_points = readtable(fullfile(latestFolderPath, 'data_points.csv'));

        valid_user_ids = intersect(string(unique(T_data_points.user_id)), string(unique(T_video_events.user_id)));

        landmarkFolder = fullfile(latestFolderPath, 'face_landmark');
        fileList = dir(fullfile(landmarkFolder, '*uncompressed.json'));
        file_user_ids = cellfun(@(name) sscanf(name, '%*[^_]_%d_'), {fileList.name});
        is_valid_file = ismember(string(file_user_ids), valid_user_ids);
        filtered_fileList = fileList(is_valid_file);
        filtered_user_ids = file_user_ids(is_valid_file);

        T_landmarks = {};
        T_blendshapes = {};

        for k = 1:length(filtered_fileList)
            current_id = filtered_user_ids(k);
            full_path = fullfile(filtered_fileList(k).folder, filtered_fileList(k).name);

            try
                [T_l_sub, T_b_sub] = loadMediapipeFaceData( ...
                    full_path, ...
                    T_video_events(T_video_events.user_id == current_id, :), ...
                    T_data_points(T_data_points.user_id == current_id, :) ...
                );
                T_landmarks{k,1} = T_l_sub;
                T_blendshapes{k,1} = T_b_sub;
            catch ME
                warning('Error processing file for user %s: %s', current_id, ME.message);
                T_landmarks{k,1} = [];
                T_blendshapes{k,1} = [];
            end
        end

        save(cacheFile, 'T_landmarks', 'T_blendshapes', '-v7.3');
    end
end
