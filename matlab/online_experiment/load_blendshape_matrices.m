function blendshapes = load_blendshape_matrices(T_master_data, resultsDir, T_video_duration, targetFs)
%LOAD_BLENDSHAPE_MATRICES
%   Reads and resamples blendshape data for each participant.
%   Returns a cell array where each cell contains a matrix
%   [timepoints × blendshape_features].

    % Preallocate output cell array
    max_duration = max(T_video_duration.duration);
    
    % participants x samples x dimensions
    blendshapes = nan(size(T_master_data,1), max_duration*targetFs, 53); %blendshapes

    for s = 1:size(T_master_data,1)
        studyID = T_master_data.study_id(s);
        userID  = T_master_data.user_id(s);

        outName = sprintf('participant_%s_%s.mat', ...
                          num2str(studyID), num2str(userID));
        outPath = fullfile(resultsDir, 'Blendshapes', outName);

        % Find the video duration for this study
        videoDuration = T_video_duration.duration( ...
                            T_video_duration.study == studyID);

        % Load blendshape file
        load(outPath, 'transformed', 'T_blendshapes_all');

        try
            % Resample blendshapes
            blendshape_interp = blendshape_resample( ...
                videoDuration, ...
                T_blendshapes_all.main.data, ...
                targetFs );

            % Store matrix
            blendshapes(s, 1:size(blendshape_interp,1),:) = blendshape_interp;
        end
    end

end
