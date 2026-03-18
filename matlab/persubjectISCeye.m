function [ISC_persubject,ISC_betweensubject] = persubjectISCeye(data,data_ref)

Nparticipant = size(data,2);

% ISC_betweensubject = nan(Nparticipant,Nparticipant);
% ISC_persubject = nan(Nparticipant,1);

if nargin == 1
    ISC_betweensubject = corr(data,data);
    
    for iParticipant = Nparticipant:-1:1
        ISC_persubject(iParticipant,1) = nanmean(ISC_betweensubject(iParticipant,setdiff(1:Nparticipant,iParticipant)));
    end
end

if nargin ==2
    for iParticipant = Nparticipant:-1:1
        ISC_persubject(iParticipant,1) = corr(data(:,iParticipant),data_ref);
    end
    ISC_betweensubject = [];
end
% for iP1 = 1:Nparticipant
%     for iP2 = 1:Nparticipant
%         ISC_betweensubject(iP1,iP2) = corr(data(:,iP1),data(:,iP2));
%     end
%     ISC_persubject(iP1,1) = nanmean(ISC_betweensubject(iP1,setdiff(1:Nparticipant,iP1)));
% end