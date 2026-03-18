function plot_isc(T_master_data, T_video_duration, targetFs, blendshapeNames)
% PLOT_ISC  Heatmaps of time-resolved ISC sorted by overall ISC.
%           One figure per video, one row per segment, separate figures
%           for gaze-X, gaze-Y, and each blendshape.
%
% Layout per figure:
%   rows = segments (video / dots_start / dots_end)
%   x    = time (windows)
%   y    = participants sorted by overall ISC (descending)

    segments  = {'video', 'dots_start', 'dots_end'};
    segLabels = {'Main video', 'Dots start', 'Dots end'};
    stepSec   = 1;
    numVideos = height(T_video_duration);

    % ---- Helper: draw one heatmap panel ------------------------------------
    function draw_panel(ax, mat, overallISC, titleStr, stepSec)
        % mat: [numWin × numP], overallISC: [numP × 1]
        [~, sortIdx] = sort(overallISC, 'descend');
        imagesc(ax, mat(:, sortIdx)');
        colormap(ax, 'hot');
        clim(ax, [0 1]);
        colorbar(ax);
        xlabel(ax, sprintf('Time (windows, %ds step)', stepSec));
        ylabel(ax, 'Participants (sorted by overall ISC)');
        title(ax, titleStr);
        axis(ax, 'tight');
    end

    for iVideo = 1:numVideos
        idxVideo = find(T_master_data.video == string(iVideo));

        % ---- Gaze X and Y --------------------------------------------------
        for xy = {'x', 'y'}
            xyStr = xy{1};
            fig = figure('Name', sprintf('ISC Gaze-%s | Video %d', upper(xyStr), iVideo), ...
                         'NumberTitle', 'off');
            tiledlayout(fig, numel(segments), 1, 'TileSpacing', 'compact', 'Padding', 'compact');

            for iSeg = 1:numel(segments)
                colT = sprintf('ISC_%s_gaze_%s_timeseries', segments{iSeg}, xyStr);
                colO = sprintf('ISC_%s_gaze_%s',            segments{iSeg}, xyStr);

                if ~ismember(colT, T_master_data.Properties.VariableNames); continue; end

                % Build matrix [numWin × numP]
                ts_cell = T_master_data.(colT)(idxVideo);
                overall = T_master_data.(colO)(idxVideo);

                numWin = max(cellfun(@(c) numel(c), ts_cell));
                mat    = nan(numWin, numel(idxVideo));
                for p = 1:numel(idxVideo)
                    v = ts_cell{p};
                    if ~isempty(v)
                        mat(1:numel(v), p) = v;
                    end
                end

                ax = nexttile;
                draw_panel(ax, mat, overall, ...
                    sprintf('%s | Gaze-%s | Video %d', segLabels{iSeg}, upper(xyStr), iVideo), stepSec);
            end
        end

        % ---- Blendshapes (one figure per blendshape) -----------------------
        for m = 1:numel(blendshapeNames)
            bsName = blendshapeNames(m);
            fig = figure('Name', sprintf('ISC %s | Video %d', bsName, iVideo), ...
                         'NumberTitle', 'off', 'Visible', 'off');   % 'off' to avoid 52 windows popping
            tiledlayout(fig, numel(segments), 1, 'TileSpacing', 'compact', 'Padding', 'compact');

            for iSeg = 1:numel(segments)
                colT = sprintf('ISC_%s_BS_%s_timeseries', segments{iSeg}, bsName);
                colO = sprintf('ISC_%s_BS_%s',            segments{iSeg}, bsName);

                if ~ismember(colT, T_master_data.Properties.VariableNames); continue; end

                ts_cell = T_master_data.(colT)(idxVideo);
                overall = T_master_data.(colO)(idxVideo);

                numWin = max(cellfun(@(c) numel(c), ts_cell));
                mat    = nan(numWin, numel(idxVideo));
                for p = 1:numel(idxVideo)
                    v = ts_cell{p};
                    if ~isempty(v) && ~isequal(v, 0)
                        mat(1:numel(v), p) = v;
                    end
                end

                ax = nexttile;
                draw_panel(ax, mat, overall, ...
                    sprintf('%s | %s | Video %d', segLabels{iSeg}, bsName, iVideo), stepSec);
            end
            set(fig, 'Visible', 'on');
        end

    end % videos
end