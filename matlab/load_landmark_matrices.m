function landmarks = load_landmark_matrices(T_master_data, video_duration, resultsDir, targetFs, part)

    max_duration = max(video_duration);
    landmarks = nan(size(T_master_data,1), max_duration*targetFs, 11, 2); %blendshapes

    for s = 1:size(T_master_data,1)
        fprintf("Saving participant %d out of %d \n", s, size(T_master_data,1))
        studyID = T_master_data.study_id(s);
        userID  = T_master_data.user_id(s);
        outName = sprintf('participant_%s_%s.mat', num2str(studyID), num2str(userID));
        outPath = fullfile(resultsDir, 'Facedata', outName);
        
        load(outPath, 'out');
        try 
            landmarks(s, 1:size(out.(part).x,1), 2:11, 1) = table2array(out.(part).x(:,470:479));
            landmarks(s,  1:size(out.(part).y,1), 2:11, 2) = table2array(out.(part).y(:,470:479));
            
            landmarks(s,  1:size(out.(part).x,1), 1, 1) = out.(part).time;
            landmarks(s,  1:size(out.(part).y,1), 1, 2) = out.(part).time;
        end
    end