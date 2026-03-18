function [X_at,R] = faceAffineTransform(X,X_can,idx_include)
% X_transformed = faceTransform(X,X_canonical)
% Function that transforms the face landmarks defined in X according to the
% canonical face defined in X_can
%
% Input
% X       : [N x 3] facial coordinates one column per x, y, z directions respectively                 
% X_can   : [N x 3] facial coordinates one column per x, y, z directions respectively
%
% Output  
% X_at    : [N x 3] transformed facial coordinates
%
% jmad/jenma, lcparra, asilvan 2023

if ~exist('idx_include','var')
    idx_include = true(size(X,1),1);
end

if ~any(X(:))
    X_at=X;
    R=zeros(4,3);
else
    % add bias term to the computation of the affine transform
    if size(X,2)==2
        X(:,3)=ones(size(X,1),1);
    end
    
    % compute the rotation matrix
    R = X(idx_include,:)\X_can(idx_include,:);
    
    % transform input facial coordinates
    X_at = X*R;
end
