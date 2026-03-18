function [roster, motivationData] = loadMotivationData(pretestDemographicsPath, studyID, roster)

    % Load the motivation test data
    warning off;
    motivationData = readtable(fullfile(strcat(pretestDemographicsPath, '/', studyID{1}, '/cognitive_load_answers_transposed.csv')));
    warning on;

    % Get all question variable names (qid_17 to qid_44)
    qidVars = motivationData.Properties.VariableNames;
    qidVars = qidVars(startsWith(qidVars,'qid_'));
    
    % Define question indices (within qid block)
    intrinsic_questions = [2, 9, 16, 23, 6, 13, 20, 27, 4, 11, 18, 25];
    extrinsic_questions = [3, 10, 17, 24, 7, 14, 21, 28, 1, 8, 15, 22];
    amotivation_questions = [5, 12, 19, 26];
    
    % Select correct variable names
    intrinsicVars  = qidVars(intrinsic_questions);
    extrinsicVars  = qidVars(extrinsic_questions);
    amotivationVars = qidVars(amotivation_questions);
    
    % Sum (omit NaNs just in case)
    motivationData.intrinsic_motivation = sum(motivationData{:, intrinsicVars}, 2, 'omitnan');
    motivationData.extrinsic_motivation = sum(motivationData{:, extrinsicVars}, 2, 'omitnan');
    motivationData.amotivation          = sum(motivationData{:, amotivationVars}, 2, 'omitnan');

    % Initialize the new columns in the roster with NaNs
    roster.intrinsic_motivation = NaN(height(roster), 1);
    roster.extrinsic_motivation = NaN(height(roster), 1);
    roster.amotivation = NaN(height(roster), 1);
    
    % Loop through each user_id in the roster
    for i = 1:height(roster)
        userid = roster.user_id(i);  % Get the current user_id
        
        % Find the row in motivationData that matches this user_id
        row_idx = find(userid == motivationData.user_id);
        
        % If a match is found, add the motivation data to the roster
        if ~isempty(row_idx)
            row_idx = row_idx(1);
            roster.intrinsic_motivation(i) = motivationData.intrinsic_motivation(row_idx);
            roster.extrinsic_motivation(i) = motivationData.extrinsic_motivation(row_idx);
            roster.amotivation(i) = motivationData.amotivation(row_idx);
        end
    end





    
   