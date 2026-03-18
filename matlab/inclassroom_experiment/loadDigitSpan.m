function roster = loadDigitSpan(folderPath, roster)

    data = readtable(strcat(folderPath,'/DigitSpan/', 'data.csv'));

    % Get list of all text files in the folder
    txtFiles = dir(fullfile(strcat(folderPath, '/DigitSpan/', 'experiment_data/'), '*.txt'));
    
    % Initialize variables to store participant IDs and digit spans
    participantIDs = {};
    digitSpans = [];
    
    % Loop through each file
    for i = 1:length(txtFiles)
        % Get the filename
        fileName = txtFiles(i).name;
        
        % Extract participant ID from the filename (assuming UUID format)
        tokens = regexp(fileName, '([a-f0-9\-]{36})', 'tokens');
        if ~isempty(tokens)
            participantID = tokens{1}{1};
            participantIDs{i} = participantID; % Store the participant ID
        else
            continue; % If no participant ID, skip this file
        end
        
        % Read the contents of the text file
        filePath = fullfile(strcat(folderPath ,'/DigitSpan/','experiment_data/'), fileName);
        fileContents = fileread(filePath);
        
        % Split the contents into lines
        lines = strsplit(fileContents, '\n');
        
        % Extract the second row and split it into parts
        if length(lines) >= 1
            lastRow = lines{end-1};
            digitSpans(i) = string(lastRow(3));
        end
    end
    
    % Create a table with participant IDs and digit spans
    digitSpanTable = table(participantIDs', digitSpans', 'VariableNames', {'ParticipantID', 'DigitSpan'});

    % Loop through the digitSpanTable and match the ParticipantID with the data table
    for i = 1:height(digitSpanTable)
        participantID = digitSpanTable.ParticipantID{i}; % Get the ParticipantID
        participantID = strcat('s.',participantID,'.txt');
        % Find matching row in the data table
        idx = strcmp(data.participant, participantID); % Match based on ParticipantID
        
        % If a match is found, assign the corresponding EMPLID
        if any(idx)
            digitSpanTable.EmplID(i) = data.emplidquestion(idx); % Assign the EMPLID
        end
    end


    % Initialize a new column in the roster table for the DigitSpan
    roster.DigitSpan = NaN(height(roster), 1); % Set to NaN initially
    
    % Loop through the roster table
    for i = 1:height(roster)
        % Get the EMPLID from the current row of the roster
        emplID = roster.EmplID(i);
        
        % Find the index in the digitSpanTable where the EMPLID matches
        idx = find(emplID == digitSpanTable.EmplID);

        if size(idx,1)
            idx = idx(1);
        end
        
        % If a match is found, add the corresponding DigitSpan to the roster table
        if ~isempty(idx)
            roster.DigitSpan(i) = digitSpanTable.DigitSpan(idx); % Assign the DigitSpan
        end
    end

