function [ISC_persubject,ISC_betweensubject,MSC_persubject] = persubjectISCeyeMovementCorrelation(data,fs)

%hilbert transform signal
Nparticipant = size(data,2);

f_cutoff = 40;
[Z,P,k]=butter(5,[f_cutoff-1 f_cutoff+1]/fs*2,'stop'); % 240Hz line noise
sos = zp2sos(Z,P,k);

fprintf('Hilbert transforming signal...')
for iParticipant = Nparticipant:-1:1
    data(:,iParticipant) = abs(hilbert(data(:,iParticipant)));    
end
fprintf('done\n')

fprintf('Low-pass filtering signal...')
for iParticipant = Nparticipant:-1:1
    data(:,iParticipant) = sosfilt(sos,data(:,iParticipant));    
end

fprintf('done\n')

data_ref = median(data,2);
ISC_betweensubject = corr(data);

fprintf('Computing ISC')
for iParticipant = Nparticipant:-1:1
    ISC_persubject(iParticipant,1) = mean(ISC_betweensubject(iParticipant,setdiff(1:Nparticipant,iParticipant)));
    
    MSC_persubject(iParticipant,1) = corr(data(:,iParticipant),data_ref);
    if rem(iParticipant,10)==0
        fprintf('.')
    end
end

fprintf('done\n')

if(0)
    figure
    subplot(1,2,1)
    hist(ISC_persubject)
    
    subplot(1,2,2)
    hist(MSC_persubject)
end