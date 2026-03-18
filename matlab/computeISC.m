function ISC_results = computeISC(T_resampled, targetFs)
    numLandmarks = size(T_resampled{find(~cellfun('isempty',T_resampled),1)}.x,2);
    targetLength = size(T_resampled{find(~cellfun('isempty',T_resampled),1)}.x,1);

    ISC_x = nan(numLandmarks, 1);
    ISC_y = nan(numLandmarks, 1);

    for iL = 1:numLandmarks
        X_mat = nan(targetLength, length(T_resampled));
        Y_mat = nan(targetLength, length(T_resampled));

        for iP = 1:length(T_resampled)
            if isempty(T_resampled{iP}), continue; end
            try
                X_mat(:, iP) = table2array(T_resampled{iP}.x(:, iL));
                Y_mat(:, iP) = table2array(T_resampled{iP}.y(:, iL));
            catch
            end
        end

        validCols = all(~isnan(X_mat));
        X_mat = X_mat(:, validCols);
        Y_mat = Y_mat(:, validCols);

        if size(X_mat, 2) < 2, continue; end

        [ISC_per_x, ~] = persubjectISCeye(X_mat);
        [ISC_per_y, ~] = persubjectISCeye(Y_mat);

        ISC_x(iL) = mean(ISC_per_x, 'omitnan');
        ISC_y(iL) = mean(ISC_per_y, 'omitnan');
    end

    ISC_results.ISC_x = ISC_x;
    ISC_results.ISC_y = ISC_y;
    ISC_results.mean_x = mean(ISC_x, 'omitnan');
    ISC_results.mean_y = mean(ISC_y, 'omitnan');
    ISC_results.overall = mean([ISC_results.mean_x, ISC_results.mean_y]);
end
