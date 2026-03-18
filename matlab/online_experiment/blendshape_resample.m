function blendshape_interp = blendshape_resample(videoDuration, blendshapes, targetFs)

    time = blendshapes.timestamp_s;
    Fs = 1/mean(diff(time));
    targetLength = round(videoDuration * targetFs); % minus dots at the beginning and end
    endTime = time(end);
    new_time = linspace(time(1), endTime, targetLength);
    Fc = 5; order = 4;
    Wn = Fc / (Fs / 2);
    [b, a] = butter(order, Wn);
    blendshape_interp = nan(size(new_time,2), size(blendshapes,2)); %52 blendshapes
    blendshape_interp(:,1) = new_time';
    for iBlendshape = 2:size(blendshapes,2)
        x = table2array(blendshapes(:, iBlendshape));
        if sum(x) > 1
            x_filt = filtfilt(b, a, x);
 
            x_interp = interp1(time, x_filt, new_time, 'linear', 'extrap');
            blendshape_interp(:, iBlendshape) = x_interp';
        end
    end