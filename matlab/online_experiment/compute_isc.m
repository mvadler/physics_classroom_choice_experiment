function T_master_data = compute_isc(T_master_data, video_data, dots_start_data, dots_end_data, ...
                                      video_blend, dots_start_blend, dots_end_blend, ...
                                      T_video_duration, targetFs, blendshapeNames)
% COMPUTE_ISC  Computes overall and time-resolved ISC for gaze (X,Y) and
%              blendshapes across video, dots_start, and dots_end segments.
%
% ISC method:  each participant correlated against the median of ALL participants
% Sliding window: 10s window, 1s step

    winSec   = 10;
    stepSec  = 1;
    winSamp  = winSec  * targetFs;
    stepSamp = stepSec * targetFs;

    segments  = {'video', 'dots_start', 'dots_end'};
    dataGaze  = {video_data, dots_start_data, dots_end_data};
    dataBlend = {video_blend, dots_start_blend, dots_end_blend};

    numVideos = height(T_video_duration);

    for iVideo = 1:numVideos
        idxVideo = find(T_master_data.video == string(iVideo));
        numP     = numel(idxVideo);

        for iSeg = 1:numel(segments)
            segName   = segments{iSeg};
            GazeCell  = dataGaze{iSeg};
            BlendCell = dataBlend{iSeg};

            fprintf('Video %d | Segment: %s\n', iVideo, segName);

            % ================================================================
            % GAZE (X and Y separately)
            % ================================================================

            % Get number of samples from first valid participant
            T_gaze = [];
            for p = 1:numP
                d = GazeCell{idxVideo(p)};
                if ~isequal(d, 0)
                    T_gaze  = size(d, 1);
                    numCols = size(d, 2);   % 10 eye landmark columns
                    break;
                end
            end

            if isempty(T_gaze) || T_gaze < winSamp
                warning('Segment %s video %d: not enough gaze samples, skipping.', segName, iVideo);
            else
                winStarts = 1 : stepSamp : (T_gaze - winSamp + 1);
                numWin    = numel(winStarts);

                % Stack all participants → [T × cols × numP]
                all_x = nan(T_gaze, numCols, numP);
                all_y = nan(T_gaze, numCols, numP);
                for p = 1:numP
                    d = GazeCell{idxVideo(p)};
                    if isequal(d, 0); continue; end
                    all_x(:, :, p) = d(1:T_gaze, :, 1);
                    all_y(:, :, p) = d(1:T_gaze, :, 2);
                end

                % Median across participants [T × cols]
                median_x = median(all_x, 3, 'omitnan');
                median_y = median(all_y, 3, 'omitnan');

                % ISC per participant [numWin × cols × numP]
                isc_gaze_x = nan(numWin, numCols, numP);
                isc_gaze_y = nan(numWin, numCols, numP);

                for p = 1:numP
                    d = GazeCell{idxVideo(p)};
                    if isequal(d, 0); continue; end
                    px = d(1:T_gaze, :, 1);
                    py = d(1:T_gaze, :, 2);

                    for w = 1:numWin
                        idx = winStarts(w) : winStarts(w) + winSamp - 1;
                        for c = 1:numCols
                            isc_gaze_x(w, c, p) = persubjectISCeye(px(idx, c), median_x(idx, c));
                            isc_gaze_y(w, c, p) = persubjectISCeye(py(idx, c), median_y(idx, c));
                        end
                    end
                end

                % Overall ISC = mean over windows and landmark cols → [numP × 1]
                overall_x = squeeze(mean(isc_gaze_x, [1 2], 'omitnan'));
                overall_y = squeeze(mean(isc_gaze_y, [1 2], 'omitnan'));

                % Column names
                colX  = sprintf('ISC_%s_gaze_x',            segName);
                colY  = sprintf('ISC_%s_gaze_y',            segName);
                colXt = sprintf('ISC_%s_gaze_x_timeseries', segName);
                colYt = sprintf('ISC_%s_gaze_y_timeseries', segName);

                % Initialise columns if needed
                for col = {colX, colY}
                    if ~ismember(col{1}, T_master_data.Properties.VariableNames)
                        T_master_data.(col{1}) = nan(height(T_master_data), 1);
                    end
                end
                for col = {colXt, colYt}
                    if ~ismember(col{1}, T_master_data.Properties.VariableNames)
                        T_master_data.(col{1}) = cell(height(T_master_data), 1);
                    end
                end

                % Store results
                for p = 1:numP
                    pid = idxVideo(p);
                    T_master_data.(colX)(pid)  = overall_x(p);
                    T_master_data.(colY)(pid)  = overall_y(p);
                    % Time series: mean over landmark cols → [numWin × 1]
                    T_master_data.(colXt){pid} = mean(isc_gaze_x(:, :, p), 2, 'omitnan');
                    T_master_data.(colYt){pid} = mean(isc_gaze_y(:, :, p), 2, 'omitnan');
                end
            end

            % ================================================================
            % BLENDSHAPES
            % ================================================================

            T_blend = [];
            for p = 1:numP
                d = BlendCell{idxVideo(p)};
                if ~isequal(d, 0)
                    T_blend = size(d, 1);
                    numBS   = size(d, 2);
                    break;
                end
            end

            if isempty(T_blend) || T_blend < winSamp
                warning('Segment %s video %d: not enough blendshape samples, skipping.', segName, iVideo);
                continue
            end

            winStartsB = 1 : stepSamp : (T_blend - winSamp + 1);
            numWinB    = numel(winStartsB);

            % Stack all participants → [T × numBS × numP]
            all_b = nan(T_blend, numBS, numP);
            for p = 1:numP
                d = BlendCell{idxVideo(p)};
                if isequal(d, 0); continue; end
                all_b(:, :, p) = d(1:T_blend, :);
            end

            % Median across participants [T × numBS]
            median_b = median(all_b, 3, 'omitnan');

            % ISC per participant [numWinB × numBS × numP]
            isc_blend = nan(numWinB, numBS, numP);

            for p = 1:numP
                d = BlendCell{idxVideo(p)};
                if isequal(d, 0); continue; end
                pb = d(1:T_blend, :);

                for w = 1:numWinB
                    idx = winStartsB(w) : winStartsB(w) + winSamp - 1;
                    for m = 1:numBS
                        isc_blend(w, m, p) = persubjectISCeye(pb(idx, m), median_b(idx, m));
                    end
                end
            end

            % Overall ISC = mean over windows → [numP × 1]
            overall_b = squeeze(mean(isc_blend, [1 2], 'omitnan'));

            % Store per blendshape
            for m = 1:numBS
                bsName = blendshapeNames(m);
                colB   = sprintf('ISC_%s_BS_%s',            segName, bsName);
                colBt  = sprintf('ISC_%s_BS_%s_timeseries', segName, bsName);

                if ~ismember(colB, T_master_data.Properties.VariableNames)
                    T_master_data.(colB)  = nan(height(T_master_data), 1);
                    T_master_data.(colBt) = cell(height(T_master_data), 1);
                end

                for p = 1:numP
                    pid = idxVideo(p);
                    T_master_data.(colB)(pid)  = overall_b(p);
                    T_master_data.(colBt){pid} = isc_blend(:, m, p);
                end
            end

        end % segments
    end % videos
end