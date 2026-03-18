function [x_interp, y_interp] = filterAndInterp(t, x, y, Fs, new_time)
    Fc = 5; order = 4;
    [b, a] = butter(order, Fc / (Fs / 2));
    x_filt = filtfilt(b, a, x);
    y_filt = filtfilt(b, a, y);

    x_interp = interp1(t, x_filt, new_time, 'linear', 'extrap');
    y_interp = interp1(t, y_filt, new_time, 'linear', 'extrap');
end
