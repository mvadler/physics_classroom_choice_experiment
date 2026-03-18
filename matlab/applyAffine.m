function [X_at_x, X_at_y] = applyAffine(x, y, X_can, idx_include)
% APPLYAFFINE Applies an affine transform to resampled landmarks
%
% Inputs:
%   T_landmarks_resampled : structure with fields
%       .x : table [numFrames x numLandmarks] of X coordinates
%       .y : table [numFrames x numLandmarks] of Y coordinates
%   X_can : canonical landmarks [numLandmarks x 2] or [numLandmarks x 3]
%
% Output:
%   T_landmarks_transformed : same structure as input, but coordinates transformed

    numFrames = size(x,1);
    numLandmarks = size(x,2);
    
    % Prepare 3D array
    X_all = zeros(numLandmarks-1, 2, numFrames);
    X_all(:,1,:) = x(:,2:end)';  % x
    X_all(:,2,:) = y(:,2:end)';  % y

    X_at_all = zeros(size(X_all));        % for transformed coordinates

    % Apply affine transform frame by frame
    for f = 1:numFrames
        X_frame = squeeze(X_all(:,:,f));  % [numLandmarks x 3]
        [X_at,R] = faceAffineTransform(X_frame, X_can, idx_include);
        X_at_all(:,:,f) = X_at;

        %scatter(X_at(:,1,1)',X_at(:,2,1)')
    end

    % Convert transformed coordinates back to 2D matrices
    X_at_x = squeeze(X_at_all(:,1,:))';  % transpose to match original frame orientation
    X_at_y = squeeze(X_at_all(:,2,:))';  % same here

end
