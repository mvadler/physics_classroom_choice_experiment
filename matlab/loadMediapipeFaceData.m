function [T_x, T_y, Fs] = loadMediapipeFaceData(fname, T_video_events, T_data_points)

    fprintf('Loading JSON file...');
    val = read_ndjson(fname);
    fprintf('done\n');

    % %% Process faceBlendshapes
    T_blendshapes_all = [];
    % 
    % if isfield(val, 'faceBlendshapes')
    %     fprintf('Converting faceBlendshapes...');
    % 
    %     % Skip empty entries
    %     is_valid = ~arrayfun(@(x) isempty(x.faceBlendshapes), val);
    %     if any(~is_valid)
    %         fprintf(' %d empty blendshapes skipped...', sum(~is_valid));
    %     end
    % 
    %     val_valid = val(is_valid);
    % 
    %     % Build table for each valid entry
    %     T_blendshapes = arrayfun(@(x) array2table([x.timestamp_s, [x.faceBlendshapes.categories.score]], ...
    %         'VariableNames', [{'timestamp_s'}, {x.faceBlendshapes.categories.categoryName}]), ...
    %         val_valid, 'UniformOutput', false);
    % 
    %     % Remove empties if any
    %     T_blendshapes_nonempty = T_blendshapes(~cellfun(@isempty, T_blendshapes));
    %     if ~isempty(T_blendshapes_nonempty)
    %         T_blendshapes = vertcat(T_blendshapes_nonempty{:});
    %     else
    %         % Create NaN table if nothing valid
    %         T_blendshapes = array2table(NaN(1, numel(val_valid(1).faceBlendshapes.categories) + 1), ...
    %             'VariableNames', [{'timestamp_s'}, {val_valid(1).faceBlendshapes.categories.categoryName}]);
    %     end
    % 
    %     % Sort by timestamp
    %     [~, idx_sort] = sort(T_blendshapes.timestamp_s);
    %     T_blendshapes = T_blendshapes(idx_sort, :);
    % 
    %     % Define start/stop from video events
    %     video_start = T_video_events.datetime(strcmp(T_video_events.point_type, 'Start'));
    %     video_stop  = T_video_events.datetime(strcmp(T_video_events.point_type, 'Stop'));
    % 
    %     % Add exact start and stop interpolated rows
    %     if height(T_blendshapes) > 1
    %         blend_cols = 2:width(T_blendshapes);
    %         start_values = arrayfun(@(c) interp1(T_blendshapes.timestamp_s, T_blendshapes{:,c}, video_start, 'linear'), blend_cols);
    %         stop_values  = arrayfun(@(c) interp1(T_blendshapes.timestamp_s, T_blendshapes{:,c}, video_stop,  'linear'), blend_cols);
    %     else
    %         % Only one row, just duplicate
    %         start_values = T_blendshapes{1, 2:end};
    %         stop_values  = T_blendshapes{1, 2:end};
    %     end
    % 
    %     T_blendshapes = [T_blendshapes; 
    %                      array2table([video_start, start_values], 'VariableNames', T_blendshapes.Properties.VariableNames); 
    %                      array2table([video_stop,  stop_values],  'VariableNames', T_blendshapes.Properties.VariableNames)];
    % 
    %     % Sampling rate (Hz)
    %     if height(T_blendshapes) > 1
    %         Fs = median(1 ./ diff(T_blendshapes.timestamp_s));
    %     else
    %         Fs = NaN;
    %     end
    % 
    %     % Keep only time range inside video
    %     mask_main = T_blendshapes.timestamp_s >= video_start & T_blendshapes.timestamp_s <= video_stop;
    %     T_blendshapes = T_blendshapes(mask_main, :);
    % 
    %     % Define segment boundaries
    %     beginningDots_end = video_start + 15;
    %     endDots_start = video_stop - 15;
    % 
    %     % Separate into segments
    %     T_blendshapes_beginningDots = T_blendshapes(T_blendshapes.timestamp_s >= video_start & T_blendshapes.timestamp_s <= beginningDots_end, :);
    %     T_blendshapes_endDots       = T_blendshapes(T_blendshapes.timestamp_s >= endDots_start & T_blendshapes.timestamp_s <= video_stop, :);
    %     T_blendshapes_main          = T_blendshapes(T_blendshapes.timestamp_s > beginningDots_end & T_blendshapes.timestamp_s < endDots_start, :);
    % 
    %     % Save to structure, mirroring T_landmarks format
    %     T_blendshapes_all.main.data = T_blendshapes_main;
    %     T_blendshapes_all.main.Fs   = Fs;
    % 
    %     T_blendshapes_all.beginningDots.data = T_blendshapes_beginningDots;
    %     T_blendshapes_all.beginningDots.Fs   = Fs;
    % 
    %     T_blendshapes_all.endDots.data = T_blendshapes_endDots;
    %     T_blendshapes_all.endDots.Fs   = Fs;
    % 
    %     fprintf('done\n');
    % end

        
    %% Process faceLandmarks
    T_landmarks = [];
    if isfield(val, 'faceLandmarks')
        fprintf('Converting faceLandmarks...');
    
        is_valid = ~arrayfun(@(x) isempty(x.faceLandmarks), val);
        if any(~is_valid)
            fprintf(' %d empty landmarks skipped...', sum(~is_valid));
        end
    
        val_valid = val(is_valid);
    
        % Get number of landmarks
        num_points = size(val_valid(1).faceLandmarks, 2);
        col_names = [{'timestamp_s'}, arrayfun(@num2str, 1:num_points, 'UniformOutput', false)];
    
        video_start = T_video_events.datetime(strcmp(T_video_events.point_type, 'Start'));
        video_stop = T_video_events.datetime(strcmp(T_video_events.point_type, 'Stop'));
    
        % X coordinates
        T_x = arrayfun(@(s) array2table([s.timestamp_s, [s.faceLandmarks.x]], ...
            'VariableNames', col_names), val_valid, 'UniformOutput', false);
        T_x_nonempty = T_x(~cellfun(@isempty,T_x));
        if ~isempty(T_x_nonempty)
            T_x = vertcat(T_x_nonempty{:});
        else
            T_x = array2table(NaN(1,num_points+1),'VariableNames',col_names);
        end
    
        % Sort and reuse index
        [~, idx_sort] = sort(T_x.timestamp_s);
        T_x = T_x(idx_sort, :);
    
        % Interpolate and keep values for the video
        if height(T_x) > 1
            % Safe to interpolate
            interpolatedValues = cellfun(@(col) interp1(T_x{:,1}, T_x{:,col}, video_start, 'linear'), num2cell(2:width(T_x)));
        else
            % Only one row: just replicate the values
            interpolatedValues = T_x{1,2:end};
        end
        T_x = [T_x; array2table([video_start, interpolatedValues], 'VariableNames',T_x.Properties.VariableNames)];

        if height(T_x) > 1
            % Safe to interpolate
            interpolatedValues = cellfun(@(col) interp1(T_x{:,1}, T_x{:,col}, video_stop, 'linear'), num2cell(2:width(T_x)));
        else
            % Only one row: just replicate the values
            interpolatedValues = T_x{1,2:end};
        end
        T_x = [T_x; array2table([video_stop, interpolatedValues], 'VariableNames',T_x.Properties.VariableNames)];

        % Y coordinates
        T_y = arrayfun(@(s) array2table([s.timestamp_s, [s.faceLandmarks.y]], ...
            'VariableNames', col_names), val_valid, 'UniformOutput', false);
        T_y_nonempty = T_y(~cellfun(@isempty,T_y));
        if ~isempty(T_y_nonempty)
            T_y = vertcat(T_y_nonempty{:});
        else
            T_y = array2table(NaN(1,num_points+1),'VariableNames',col_names);
        end
    
        % Sort and reuse index
        [~, idx_sort] = sort(T_y.timestamp_s);
        T_y = T_y(idx_sort, :);
    

        if height(T_y) > 1
            % Safe to interpolate
            interpolatedValues = cellfun(@(col) interp1(T_y{:,1}, T_y{:,col}, video_start, 'linear'), num2cell(2:width(T_y)));
        else
            % Only one row: just replicate the values
            interpolatedValues = T_y{1,2:end};
        end
        T_y = [T_y; array2table([video_start, interpolatedValues], 'VariableNames',T_y.Properties.VariableNames)];

        if height(T_y) > 1
            % Safe to interpolate
            interpolatedValues = cellfun(@(col) interp1(T_y{:,1}, T_y{:,col}, video_stop, 'linear'), num2cell(2:width(T_y)));
        else
            % Only one row: just replicate the values
            interpolatedValues = T_y{1,2:end};
        end
        T_y = [T_y; array2table([video_stop, interpolatedValues], 'VariableNames',T_y.Properties.VariableNames)];
    
        % Create a master time vector
        time_range = T_x.timestamp_s;
        mask = time_range >= video_start & time_range <= video_stop;
        time_master = time_range(mask);
    
        Fs = median(1./diff(T_x.timestamp_s)); % in Hz 1/s
        
        T_x = T_x(ismember(T_x.timestamp_s, time_master), :);
        T_y = T_y(ismember(T_y.timestamp_s, time_master), :);
    
        [~, idx_sort] = sort(T_x.timestamp_s);
        T_x = T_x(idx_sort, :);
        T_y = T_y(idx_sort, :);  % reuse same idx_sort since timestamps now match
    
        fprintf('done\n');
    end
end
