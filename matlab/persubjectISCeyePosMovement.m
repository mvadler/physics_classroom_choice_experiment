function [ISC_persubject,ISC_betweensubject,MSC_persubject] = persubjectISCeyePosMovement(X,Y,state)
if ~exist('state','var')
   state = 'norm';
end

XY = permute(cat(3,X,Y),[ 1 3 2]);
Nparticipant = size(X,2);

%normalize vectors to unit length
for iParticipant = Nparticipant:-1:1
    
    vector = imag(hilbert(XY(:,:,iParticipant)));
    
    %lag x temporal derivative
%     vector = XY((samplelag):end,:,iParticipant) - XY(1:end-(samplelag-1),:,iParticipant);
    
    %normalize vectors to unit length
    vector_length = sqrt(nansum(vector.*vector,2));
    vector_norm = zeros(size(vector));
    vector_norm(vector_length~=0,:) = vector(vector_length~=0,:)./vector_length(vector_length~=0,:);
    
    sigma_vec(:,:,iParticipant) = vector_norm;
    mu_ii(:,iParticipant) = nanmean(sigma_vec(:,:,iParticipant))';
end

ISC_betweensubject = zeros(Nparticipant,Nparticipant);
ISC_persubject = NaN(Nparticipant,1);

fprintf('Computing inter-subject correlation')
for iParticipant = 1:Nparticipant
    for jParticipant = (iParticipant+1):Nparticipant
        
        %between subject cosine distance
        vector_i = sigma_vec(:,:,iParticipant);
        vector_j = sigma_vec(:,:,jParticipant);
        vector_product = vector_i.*vector_j;
        
        idx_nzero = sum(vector_i,2)~=0 & sum(vector_j,2)~=0;
        
        cos_dist_ij = abs(nansum(vector_product(idx_nzero),2));
        
        %between subject "direction correlation"
        if strcmpi(state,'norm')
            %average of vectors across subjects
            mu_ij = mu_ii(:,iParticipant)'*mu_ii(:,jParticipant);            
            ISC_betweensubject(iParticipant,jParticipant) = mean(cos_dist_ij) - mu_ij;
        else
            ISC_betweensubject(iParticipant,jParticipant) = mean(cos_dist_ij);
        end
        
%         ISC_betweensubject(jParticipant,iParticipant) = ISC_betweensubject(iParticipant,jParticipant);
    end
    
    %inter-subject correlation
    ISC_persubject(iParticipant,1) = nanmean(ISC_betweensubject(iParticipant,setdiff(1:Nparticipant,iParticipant)));
    
    if Nparticipant>100, if rem(iParticipant,10)==0, fprintf('.'), end
    else, fprintf('.'); end
end

ISC_betweensubject = ISC_betweensubject+ISC_betweensubject';

fprintf('done\n')

%% median-subject correlation
sigma_vec_m = nanmean(sigma_vec,3);
mu_m = nanmean(sigma_vec_m,1);

fprintf('Computing median-subject correlation')
%average vector
for iParticipant = Nparticipant:-1:1
    if Nparticipant>100, if rem(iParticipant,10)==0, fprintf('.'), end
    else, fprintf('.'); end
    
    %between subject cosine distance
    cos_dist_ij = abs(nansum(sigma_vec(:,:,iParticipant).*sigma_vec_m,2));
    
    if strcmpi(state,'norm')
        %average of vectors across subjects
        mu_ii = nanmean(sigma_vec(:,:,iParticipant));
    
        %inter-subject correlation
        MSC_persubject(iParticipant,1) = nanmean(cos_dist_ij) - mu_ii*mu_m';
    else
        %inter-subject correlation
        MSC_persubject(iParticipant,1) = nanmean(cos_dist_ij);
    end
end

fprintf('done\n')

bla = 1;

if(0)
    figure
    subplot(1,2,1)
    hist(ISC_persubject)
    
    subplot(1,2,2)
    hist(MSC_persubject)        
end