function [T_x, T_y, Fs, T_blendshapes_all] = loadMediapipeFaceData(fname, T_video_events, T_data_points)

    fprintf('Loading JSON file...');
    val = read_ndjson(fname);
    fprintf('done\n');

    %% Process faceBlendshapes
    T_blendshapes_all = [];

    if isfield(val, 'faceBlendshapes')
        fprintf('Converting faceBlendshapes...');

        % Skip empty entries
        is_valid = ~arrayfun(@(x) isempty(x.faceBlendshapes), val);
        if any(~is_valid)
            fprintf(' %d empty blendshapes skipped...', sum(~is_valid));
        end
        val_valid = val(is_valid);

        % Extract category names once from the first valid entry
        cats          = val_valid(1).faceBlendshapes.categories;
        categoryNames = {cats.categoryName};
        col_names     = [{'timestamp_s'}, categoryNames];

        % Build table for each valid entry
        T_blendshapes = arrayfun(@(x) array2table( ...
            [x.timestamp_s, [x.faceBlendshapes.categories.score]], ...
            'VariableNames', col_names), ...
            val_valid, 'UniformOutput', false);

        % Remove empties and vertcat
        T_blendshapes_nonempty = T_blendshapes(~cellfun(@isempty, T_blendshapes));
        if ~isempty(T_blendshapes_nonempty)
            T_blendshapes = vertcat(T_blendshapes_nonempty{:});
        else
            T_blendshapes = array2table( ...
                NaN(1, numel(categoryNames) + 1), ...
                'VariableNames', col_names);
        end

        % Sort by timestamp
        [~, idx_sort] = sort(T_blendshapes.timestamp_s);
        T_blendshapes = T_blendshapes(idx_sort, :);

        % Define start/stop from video events
        video_start = T_video_events.datetime(strcmp(T_video_events.point_type, 'Start'));
        video_stop  = T_video_events.datetime(strcmp(T_video_events.point_type, 'Stop'));

        % Interpolate exact start/stop rows and append
        blend_cols = 2:width(T_blendshapes);
        if height(T_blendshapes) > 1
            start_values = arrayfun(@(c) interp1(T_blendshapes.timestamp_s, T_blendshapes{:,c}, video_start, 'linear'), blend_cols);
            stop_values  = arrayfun(@(c) interp1(T_blendshapes.timestamp_s, T_blendshapes{:,c}, video_stop,  'linear'), blend_cols);
        else
            start_values = T_blendshapes{1, 2:end};
            stop_values  = T_blendshapes{1, 2:end};
        end

        T_blendshapes = [T_blendshapes;
            array2table([video_start, start_values], 'VariableNames', col_names);
            array2table([video_stop,  stop_values],  'VariableNames', col_names)];

        % Sort, deduplicate, then trim to video range
        [~, idx_sort]  = sort(T_blendshapes.timestamp_s);
        T_blendshapes  = T_blendshapes(idx_sort, :);
        [~, idx_unique] = unique(T_blendshapes.timestamp_s, 'stable');
        T_blendshapes  = T_blendshapes(idx_unique, :);

        mask_main     = T_blendshapes.timestamp_s >= video_start & ...
                        T_blendshapes.timestamp_s <= video_stop;
        T_blendshapes = T_blendshapes(mask_main, :);

        % Sampling rate — computed on clean, deduplicated timestamps
        if height(T_blendshapes) > 1
            Fs_blend = median(1 ./ diff(T_blendshapes.timestamp_s));
        else
            Fs_blend = NaN;
        end

        % Segment boundaries
        beginningDots_end = video_start + 15;
        endDots_start     = video_stop  - 15;

        T_blendshapes_all.main.data          = T_blendshapes(T_blendshapes.timestamp_s >  beginningDots_end & ...
                                                              T_blendshapes.timestamp_s <  endDots_start, :);
        T_blendshapes_all.beginningDots.data = T_blendshapes(T_blendshapes.timestamp_s >= video_start & ...
                                                              T_blendshapes.timestamp_s <= beginningDots_end, :);
        T_blendshapes_all.endDots.data       = T_blendshapes(T_blendshapes.timestamp_s >= endDots_start & ...
                                                              T_blendshapes.timestamp_s <= video_stop, :);

        T_blendshapes_all.main.Fs          = Fs_blend;
        T_blendshapes_all.beginningDots.Fs = Fs_blend;
        T_blendshapes_all.endDots.Fs       = Fs_blend;

        fprintf('done\n');
    end

    %% Process faceLandmarks
    T_x = [];
    T_y = [];
    Fs  = NaN;

    if isfield(val, 'faceLandmarks')
        fprintf('Converting faceLandmarks...');

        is_valid = ~arrayfun(@(x) isempty(x.faceLandmarks), val);
        if any(~is_valid)
            fprintf(' %d empty landmarks skipped...', sum(~is_valid));
        end
        val_valid = val(is_valid);

        num_points = size(val_valid(1).faceLandmarks, 2);
        col_names  = [{'timestamp_s'}, arrayfun(@num2str, 1:num_points, 'UniformOutput', false)];

        video_start = T_video_events.datetime(strcmp(T_video_events.point_type, 'Start'));
        video_stop  = T_video_events.datetime(strcmp(T_video_events.point_type, 'Stop'));

        % --- X coordinates ---
        T_x = arrayfun(@(s) array2table([s.timestamp_s, [s.faceLandmarks.x]], ...
            'VariableNames', col_names), val_valid, 'UniformOutput', false);
        T_x = T_x(~cellfun(@isempty, T_x));
        if ~isempty(T_x)
            T_x = vertcat(T_x{:});
        else
            T_x = array2table(NaN(1, num_points+1), 'VariableNames', col_names);
        end

        [~, idx_sort] = sort(T_x.timestamp_s);
        T_x = T_x(idx_sort, :);

        % Interpolate boundary rows
        for t_boundary = [video_start, video_stop]
            if height(T_x) > 1
                interp_vals = arrayfun(@(c) interp1(T_x{:,1}, T_x{:,c}, t_boundary, 'linear'), 2:width(T_x));
            else
                interp_vals = T_x{1, 2:end};
            end
            T_x = [T_x; array2table([t_boundary, interp_vals], 'VariableNames', col_names)];
        end

        % --- Y coordinates ---
        T_y = arrayfun(@(s) array2table([s.timestamp_s, [s.faceLandmarks.y]], ...
            'VariableNames', col_names), val_valid, 'UniformOutput', false);
        T_y = T_y(~cellfun(@isempty, T_y));
        if ~isempty(T_y)
            T_y = vertcat(T_y{:});
        else
            T_y = array2table(NaN(1, num_points+1), 'VariableNames', col_names);
        end

        [~, idx_sort] = sort(T_y.timestamp_s);
        T_y = T_y(idx_sort, :);

        for t_boundary = [video_start, video_stop]
            if height(T_y) > 1
                interp_vals = arrayfun(@(c) interp1(T_y{:,1}, T_y{:,c}, t_boundary, 'linear'), 2:width(T_y));
            else
                interp_vals = T_y{1, 2:end};
            end
            T_y = [T_y; array2table([t_boundary, interp_vals], 'VariableNames', col_names)];
        end

        % Sort and deduplicate both tables
        [~, idx_sort]   = sort(T_x.timestamp_s);
        T_x             = T_x(idx_sort, :);
        [~, idx_sort]   = sort(T_y.timestamp_s);
        T_y             = T_y(idx_sort, :);

        [~, idx_unique] = unique(T_x.timestamp_s, 'stable');
        T_x             = T_x(idx_unique, :);
        T_y             = T_y(idx_unique, :);   % same indices — timestamps match

        % Trim to video range
        mask = T_x.timestamp_s >= video_start & T_x.timestamp_s <= video_stop;
        T_x  = T_x(mask, :);
        T_y  = T_y(mask, :);

        % Fs computed on clean timestamps
        Fs = median(1 ./ diff(T_x.timestamp_s));

        fprintf('done\n');
    end
end