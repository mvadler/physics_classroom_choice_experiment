function allStartDotsData = convertToMatrix(T_master_data, numTime, data)

% Number of participants (rows in your final matrix)
numParticipants = size(T_master_data,1);
numDims = 10;
numVars = 2;

% Preallocate full matrix with zeros
allStartDotsData = zeros(numParticipants, numTime, numDims, numVars);

% Loop through your cell array
for i = 1:numParticipants
    if i > numel(data)
        continue;  % participant missing, leave zeros
    end
    
    D = data{i};
    
    % Handle nested cells (e.g., dots_start_data{i}{1})
    if iscell(D)
        D = D{1};
    end
    
    % Skip empty or zero cells
    if isempty(D) || isequal(D,0)
        continue;
    end
    
    % Get number of rows to copy (cannot exceed 1500)
    nRows = min(size(D,1), numTime);
    
    % Copy data into preallocated matrix
    allStartDotsData(i, 1:nRows, :, :) = D(1:nRows, 1:numDims, 1:numVars);  % 1:numDims -> X/Y
end

