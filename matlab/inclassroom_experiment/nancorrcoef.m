function [c,p,N]=nancorrcoef(x,y)
% [c,p,N]=nancorrcoef(x,y)
%
% Computes correlation coefficients and p-values in the precesence of NaN
% for each pair of rows in matrix x and y. Returns also number of elements 
% used to compute c for each pairing. 

% Feb 23, 2016, Lucas Parra

if nargin==1
    y = x;
end

Mx=size(x,2);
My=size(y,2);

c=nan(Mx,My);p=c;
for i=1:Mx,
    for j=1:My
        indx = find(~isnan(x(:,i).*y(:,j)));
        N(i,j) = length(indx); 
        if N(i,j)>1
            [ctmp,ptmp] = corrcoef(x(indx,i),y(indx,j));
            c(i,j) = ctmp(1,2);
            p(i,j) = ptmp(1,2);
        end
    end
end

