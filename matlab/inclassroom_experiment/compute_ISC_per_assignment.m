function T_master_data = compute_ISC_per_assignment(T_master_data, T_video_duration, M_StartDotsData, M_EndDotsData, M_VideoData, targetFs, assignmentIdx)

nVideos = height(T_video_duration);

% ===== Dynamic column names =====
colDotsBegin = sprintf('ISC_assignment%d_dots_beginning', assignmentIdx);
colDotsEnd   = sprintf('ISC_assignment%d_dots_end', assignmentIdx);
colVideo     = sprintf('ISC_assignment%d_video', assignmentIdx);

% Create columns if they don't exist
if ~ismember(colDotsBegin, T_master_data.Properties.VariableNames)
    T_master_data.(colDotsBegin) = nan(height(T_master_data),1);
    T_master_data.(colDotsEnd)   = nan(height(T_master_data),1);
    T_master_data.(colVideo)     = nan(height(T_master_data),1);
end

for iVideo = 1:nVideos
    colName = sprintf('Assignment%d_video', assignmentIdx);
    idx = T_master_data.(colName) == iVideo;
    if sum(idx) < 2
        continue
    end

    duration = T_video_duration.Duration(iVideo);
    participantIdx = find(idx);

    % ===== GROUP MEANS =====
    tDots = 600:1400;
    tVideo = 1:(duration * targetFs);

    means_x_dots_beginning = mean(mean(M_StartDotsData(idx,tDots,2:end,1),3,'omitnan'),1,'omitnan');
    means_y_dots_beginning = mean(mean(M_StartDotsData(idx,tDots,2:end,2),3,'omitnan'),1,'omitnan');

    means_x_dots_end = mean(mean(M_EndDotsData(idx,tDots,2:end,1),3,'omitnan'),1,'omitnan');
    means_y_dots_end = mean(mean(M_EndDotsData(idx,tDots,2:end,2),3,'omitnan'),1,'omitnan');

    means_x_video = mean(mean(M_VideoData(idx,tVideo,2:end,1),3,'omitnan'),1,'omitnan');
    means_y_video = mean(mean(M_VideoData(idx,tVideo,2:end,2),3,'omitnan'),1,'omitnan');

    % ===== PER PARTICIPANT =====
    for i = 1:numel(participantIdx)

        pIdx = participantIdx(i);

        if all(M_StartDotsData(pIdx,:,:,:) == 0)
            continue
        end

        % --- Dots beginning ---
        subj_x = mean(M_StartDotsData(pIdx,tDots,2:end,1),3,'omitnan')';
        subj_y = mean(M_StartDotsData(pIdx,tDots,2:end,2),3,'omitnan')';

        ISC_x = persubjectISCeye(subj_x, means_x_dots_beginning(1:end)');
        ISC_y = persubjectISCeye(subj_y, means_y_dots_beginning(1:end)');

        T_master_data.(colDotsBegin)(pIdx) = mean([ISC_x, ISC_y]);

        % --- Dots end ---
        subj_x = mean(M_EndDotsData(pIdx,tDots,2:end,1),3,'omitnan')';
        subj_y = mean(M_EndDotsData(pIdx,tDots,2:end,2),3,'omitnan')';

        ISC_x = persubjectISCeye(subj_x, means_x_dots_end(1:end)');
        ISC_y = persubjectISCeye(subj_y, means_y_dots_end(1:end)');

        T_master_data.(colDotsEnd)(pIdx) = mean([ISC_x, ISC_y]);

        % --- Video ---
        subj_x = mean(M_VideoData(pIdx,tVideo,2:end,1),3,'omitnan')';
        subj_y = mean(M_VideoData(pIdx,tVideo,2:end,2),3,'omitnan')';

        ISC_x = persubjectISCeye(subj_x, means_x_video');
        ISC_y = persubjectISCeye(subj_y, means_y_video');

        T_master_data.(colVideo)(pIdx) = mean([ISC_x, ISC_y]);
    end
end
end
