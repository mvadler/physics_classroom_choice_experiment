close all;
clear all;
clc;

visualize = 1;

% model = performance ~ motivation + cognitive_load + interest +
% prior_knowledge + (video|1)

n_topics = 7;
n_videos_per_topic = 3;
n_per_video = 50;

n_videos_total = n_topics * n_videos_per_topic;
N = n_videos_total * n_per_video;

% Group assignment: half assigned, half choose
group = [zeros(N/2, 1); ones(N/2, 1)];
group = group(randperm(N)); % shuffle to randomize order

% Fixed effect coefficients
% motivation: https://link.springer.com/chapter/10.1007/978-3-319-56083-0_3
% perceived academic control: https://pmc.ncbi.nlm.nih.gov/articles/PMC5339277/
% situation interest: https://www.sciencedirect.com/science/article/pii/S1041608015001156
% attention
% value
% prior knowledge
% choice: https://link.springer.com/article/10.1007/s12564-024-10013-2
beta = [0.27, 0.17, 0.32, 0.6, 0.1, 0.5, 0.12]; % motivation, perceived_competence, interest, engagement/attention, value_usefulness, prior_knowledge, choice

% Variance parameters
sd_resid = 0.5;     % residual SD
sd_video = 6.25;   % random intercept SD for videos

% Assign video IDs
video_ids = repelem(1:n_videos_total, n_per_video)';
topic_ids = repelem(repelem(1:n_topics, n_videos_per_topic), n_per_video)';

% Generate predictors
% source: https://doi.org/10.1080/10872981.2023.2242597
% intrinsic motivation
mu = 4.35; sigma = 0.99; x = mu + sigma * randn(1, N);
intrinsic_motivation = x;

% extrinsic motivation
mu = 4.84; sigma = 0.82; x = mu + sigma * randn(1, N);
extrinsic_motivation = x;

% amotivation
mu = 2.35; sigma = 0.78; x = mu + sigma * randn(1, N);
amotivation = x;

motivation = round((intrinsic_motivation + extrinsic_motivation + amotivation)');
perceived_competence = round(rand(N,1)*42 + 1);
interest = round(rand(N,1)*49 + 1);
value_usefulness = round(rand(N,1)*49 + 1);
prior_knowledge = round(rand(N,1)*10);
attention = rand(N,1);

% Random intercepts per video
video_effects = sd_video * rand(n_videos_total,1);
video_random = video_effects(video_ids);

% Simulate performance
X = [motivation, perceived_competence, interest, attention, value_usefulness, prior_knowledge, group];
y = round(X * beta' + video_random + sd_resid * rand(N,1));

tbl = table(y, motivation, perceived_competence, interest, attention, value_usefulness, prior_knowledge, ...
    group, categorical(video_ids), categorical(topic_ids), ...
    'VariableNames', {'performance','motivation','perceived_competence','interest', 'attention', 'value_usefulness','prior_knowledge','group','video','topic'});

% Fit model
lme = fitlme(tbl, 'performance ~ group + motivation + perceived_competence + interest + attention + value_usefulness + prior_knowledge + topic + (1|video)')

%% sample size simulation

% Parameters
target_power = 0.80;
alpha = 0.05;
n_sim = 100;  % number of simulations per sample size
sample_sizes = 100:100:2000;  % try sample sizes from 100 to 2000


power_results = zeros(length(sample_sizes),1);

for s = 1:length(sample_sizes)
    N = sample_sizes(s);
    
    % Settings for this sample size
    n_topics = 3;
    n_videos_per_topic = 4;
    n_videos_total = n_topics * n_videos_per_topic;
    n_per_video = floor(N / n_videos_total);
    N = n_per_video * n_videos_total;  % adjust to multiple of video count

    sig_count = 0;
    
    for sim = 1:n_sim
        % Group assignment
        group = [zeros(N/2, 1); ones(N/2, 1)];
        group = group(randperm(N));
        
        % Generate IDs
        video_ids = repelem(1:n_videos_total, n_per_video)';
        topic_ids = repelem(repelem(1:n_topics, n_videos_per_topic), n_per_video)';
        
        % Generate predictors
        mu = 4.35; sigma = 0.99;
        intrinsic = mu + sigma * randn(N,1);
        mu = 4.84; sigma = 0.82;
        extrinsic = mu + sigma * randn(N,1);
        mu = 2.35; sigma = 0.78;
        amotivation = mu + sigma * randn(N,1);
        motivation = round(intrinsic + extrinsic + amotivation);
        
        perceived_competence = round(rand(N,1)*42 + 1);
        interest = round(rand(N,1)*49 + 1);
        value_usefulness = round(rand(N,1)*49 + 1);
        prior_knowledge = round(rand(N,1)*10);
        attention = rand(N,1);

        % Random intercepts
        video_effects = sd_video * randn(n_videos_total,1);
        video_random = video_effects(video_ids);

        % Simulate outcome
        X = [motivation, perceived_competence, interest, attention, value_usefulness, prior_knowledge, group];
        y = round(X * beta' + video_random + sd_resid * randn(N,1));
        
        tbl = table(y, motivation, perceived_competence, interest, attention, ...
            value_usefulness, prior_knowledge, group, ...
            categorical(video_ids), categorical(topic_ids), ...
            'VariableNames', {'performance','motivation','perceived_competence','interest', ...
            'attention', 'value_usefulness','prior_knowledge','group','video','topic'});
        
        % Fit model
        lme = fitlme(tbl, 'performance ~ group + motivation + perceived_competence + interest + attention + value_usefulness + prior_knowledge + topic + (1|video)');
        
        % Extract p-value for group
        pval = lme.Coefficients.pValue(strcmp(lme.CoefficientNames, 'group'));
        if pval < alpha
            sig_count = sig_count + 1;
        end
    end
    
    % Store power estimate
    power_results(s) = sig_count / n_sim;
    fprintf('N = %d → Power = %.2f\n', N, power_results(s));
end

% Plot power curve
figure;
plot(sample_sizes/n_videos_total, power_results, '-o');
xlabel('Sample Size per experiment (N)');
ylabel('Power');
title('Power Analysis for Detecting Effect of Group (Choice)');
grid on;
yline(target_power, '--r', 'Target Power = 0.80');

