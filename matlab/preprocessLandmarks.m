function T_resampled = preprocessLandmarks(T_landmarks, videoDuration, targetFs, visualize)
    targetLength = round(videoDuration * targetFs);
    numLandmarks = 10; % pupils only (468–476)

    T_resampled = cell(size(T_landmarks));

    for iP = 1:length(T_landmarks)
        T = T_landmarks{iP};
        if isempty(T), continue; end

        timeVec = T.x.timestamp_s;
        T_x = T.x; T_y = T.y;
        Fs = T.Fs;

        % Align last 'videoDuration' seconds
        endTime = timeVec(end);
        startTime = endTime - videoDuration;
        idx = timeVec >= startTime & timeVec <= endTime;
        if sum(idx) < 10, continue; end

        aligned_time = timeVec(idx);
        x_cut = table2array(T_x(idx,:));
        y_cut = table2array(T_y(idx,:));

        x_resampled_all = nan(targetLength, numLandmarks);
        y_resampled_all = nan(targetLength, numLandmarks);
        new_time = linspace(startTime, endTime, targetLength);

        for iL = 468:476
            [x_interp, y_interp] = filterAndInterp(aligned_time, ...
                                                   x_cut(:,iL), ...
                                                   y_cut(:,iL), Fs, new_time);
            x_resampled_all(:, iL-467) = x_interp;
            y_resampled_all(:, iL-467) = y_interp;
        end

        T_resampled{iP,1}.x = array2table(x_resampled_all);
        T_resampled{iP,1}.y = array2table(y_resampled_all);
        T_resampled{iP,1}.time = new_time(:);
        T_resampled{iP,1}.Fs = targetFs;
    end
end
