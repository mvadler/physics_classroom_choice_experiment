function [T_landmarks_resampled] = resampleDots(videoDuration, T_landmarks, targetFs)

    timeVec = T_landmarks.x.timestamp_s;
    T_x = T_landmarks.x;
    T_y = T_landmarks.y;
    Fs  = T_landmarks.Fs;
    numLandmarks = size(T_landmarks.x, 2);
    targetLength = round(videoDuration * targetFs);

    endTime = timeVec(end);
    if size(T_x,1) < 10
        warning('User %s in study %s has insufficient data. Skipping.', string(current_id), studyID);
    end
    x_resampled_all = nan(targetLength, numLandmarks);
    y_resampled_all = nan(targetLength, numLandmarks);
    new_time = linspace(timeVec(1), endTime, targetLength);

    for iLandmark = 1:numLandmarks
        x = table2array(T_x(:, iLandmark));
        y = table2array(T_y(:, iLandmark));

        Fc = 5; order = 4;
        Wn = Fc / (Fs / 2);
        [b, a] = butter(order, Wn);
        x_filt = filtfilt(b, a, x);
        y_filt = filtfilt(b, a, y);

        x_interp = interp1(timeVec, x_filt, new_time, 'linear', 'extrap');
        y_interp = interp1(timeVec, y_filt, new_time, 'linear', 'extrap');

        x_resampled_all(:, iLandmark) = x_interp(:);
        y_resampled_all(:, iLandmark) = y_interp(:);
    end
    
    new_time = new_time - new_time(1);
    % Extract only the 8-second segment (6s to 14s)
    segIdx = new_time >= 6 & new_time <= 14;
    x_resampled_all = x_resampled_all(segIdx, :);
    y_resampled_all = y_resampled_all(segIdx, :);
    new_time = new_time(segIdx);

    % plot((new_time-new_time(1)),mean(x_resampled_all,2)); xlabel('time
    % (minutes)');
    % Save to the correct study group
    T_landmarks_resampled.x = array2table(x_resampled_all);
    T_landmarks_resampled.y = array2table(y_resampled_all);
    T_landmarks_resampled.time = new_time(:);
    T_landmarks_resampled.Fs = targetFs;
