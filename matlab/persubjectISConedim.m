function [ISC_persubject,ISC_betweensubject] = persubjectISConedim(data,data_ref)
% [ISC_persubject,ISC_betweensubject] = persubjectISConedim(data,data_ref)
%
% Input: 
% data        : time x subjects
% data_ref    : time x 1
%
% Output:
% ISC_persubject       : Inter-subject correlation  % average over subjects)
% ISC_betweensubject   : Between subject correlation (full correlation matrix) 
%
% jmad/jenma 2019

Nparticipant = size(data,2);

% if no reference time-series is given
if nargin ==1
    ISC_betweensubject = corr(data,data);
       
    for iParticipant = Nparticipant:-1:1
        ISC_persubject(iParticipant,1) = nanmean(ISC_betweensubject(iParticipant,setdiff(1:Nparticipant,iParticipant)));
    end
else
% with reference time-series
    ISC_persubject = corr(data,data_ref); 
    ISC_betweensubject=[]; % cant do between subject correlation with a reference time-series
end