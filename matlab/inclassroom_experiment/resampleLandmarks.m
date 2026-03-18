function [x_resampled_all, y_resampled_all, new_time] = resample(videoDuration, T_x, T_y, Fs, targetFs)

    timeVec = T_x.timestamp_s;
    numLandmarks = size(T_x, 2);
    targetLength = round(videoDuration * targetFs); % minus dots at the beginning and end

    endTime = timeVec(end);
    if size(T_x,1) < 10 | Fs < 3
        warning('User %s in study %s has insufficient data. Skipping.', string(current_id), studyID);
    end
    x_resampled_all = nan(targetLength, numLandmarks);
    y_resampled_all = nan(targetLength, numLandmarks);
    new_time = linspace(timeVec(1), endTime, targetLength);

    for iLandmark = 2:numLandmarks
        x = table2array(T_x(:, iLandmark));
        y = table2array(T_y(:, iLandmark));
        
        Fc = 2; order = 4;
        if Fs < Fc*2
            error('Sampling rate less than 10 Hz');
        end

        Wn = Fc / (Fs / 2);
        [b, a] = butter(order, Wn);
        x_filt = filtfilt(b, a, x);
        y_filt = filtfilt(b, a, y);

        x_interp = interp1(timeVec, x_filt, new_time, 'linear', 'extrap');
        y_interp = interp1(timeVec, y_filt, new_time, 'linear', 'extrap');

        x_resampled_all(:, iLandmark) = x_interp(:);
        y_resampled_all(:, iLandmark) = y_interp(:);
    end
    % plot((new_time-new_time(1))/60,mean(x_resampled_all,2)); xlabel('time
    % (minutes)');




