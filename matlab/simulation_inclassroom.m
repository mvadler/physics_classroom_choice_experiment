%% Power simulation parameters
n_sessions = 7;
videos_per_session = 3;
n_videos_total = n_sessions*videos_per_session;  % total videos

sd_resid = 0.5;
sd_video = 0.2;
sd_participant = 0.1;

beta_0 = 6;

beta_condition = 0.13;
beta_motivation = 0.3;
beta_prior = 0.2;
beta_ISC = 0.1;

n_sim = 100;              % simulations per sample size
sample_sizes = 60:10:180; % participants to test

power_results = zeros(size(sample_sizes));

dropout_rate = 0.30; % 25% attrition

for s = 1:length(sample_sizes)
    n_participants = sample_sizes(s);
    N_full = n_participants * n_sessions;
    sig_count = 0;

    for sim = 1:n_sim
        %% Participant IDs and session IDs
        participant_ids = repelem((1:n_participants)', n_sessions);
        session_ids = repmat((1:n_sessions)', n_participants, 1);

        %% Condition: half choose, half assigned
        condition_participant = [ones(n_participants/2,1); zeros(n_participants/2,1)];
        condition_participant = condition_participant(randperm(n_participants));
        condition = repelem(condition_participant, n_sessions);

        %% Participant-level predictors
        motivation_all = 0.3 + 0.05*randn(n_participants,1);
        prior_knowledge_all = rand(n_participants,1)*10;
        motivation = repelem(motivation_all, n_sessions);
        prior_knowledge = repelem(prior_knowledge_all, n_sessions);

        %% Session-level predictor
        ISC = rand(N_full,1);

        %% Simulate 30% dropout
        keep_participant = rand(n_participants,1) > dropout_rate;
        keep_ids = find(keep_participant);
        keep_mask = ismember(participant_ids, keep_ids);

        % Apply dropout mask
        participant_ids = participant_ids(keep_mask);
        session_ids     = session_ids(keep_mask);
        condition       = condition(keep_mask);
        motivation      = motivation(keep_mask);
        prior_knowledge = prior_knowledge(keep_mask);
        ISC             = ISC(keep_mask);

        N = length(participant_ids); % updated N after dropout

        %% Video assignment per session
        video_ids = zeros(N,1);
        unique_participants = unique(participant_ids);
        for p = unique_participants'
            for sess = 1:n_sessions
                idx = (participant_ids==p & session_ids==sess);
                if any(idx)
                    video_ids(idx) = randsample(videos_per_session,1);
                end
            end
        end
        video_ids = mod(video_ids-1, n_videos_total)+1; % map to total video pool

        %% Random effects
        video_effects = sd_video*randn(n_videos_total,1);
        video_random = video_effects(video_ids);

        participant_effects = sd_participant*randn(n_participants,1);
        participant_random = participant_effects(participant_ids);

        %% Simulate outcome
        y = beta_0 + beta_condition*condition + beta_motivation*motivation + beta_prior*prior_knowledge + ...
            beta_ISC*ISC + video_random + participant_random + sd_resid*randn(N,1);

        y = max(0, min(10, y));

        %% Build table
        tbl = table(y, condition, prior_knowledge, ISC, motivation, ...
            categorical(video_ids), categorical(participant_ids), categorical(session_ids), ...
            'VariableNames', {'Exam_Performance','condition','prior_knowledge','ISC','motivation','video','participant','session'});

        %% Fit linear mixed model
        lme = fitlme(tbl, 'Exam_Performance ~ condition + prior_knowledge + ISC + motivation + (1|participant) + (1|video)');
        pval = lme.Coefficients.pValue(strcmp(lme.CoefficientNames,'condition'));

        if pval < 0.05
            sig_count = sig_count + 1;
        end
    end

    %% Store power
    power_results(s) = sig_count / n_sim;
    fprintf('N = %d → Power = %.2f\n', n_participants, power_results(s));
end

%% Plot power curve
figure('Color','white','Position',[200 200 300 200]); hold on;
plot(sample_sizes, power_results, '-o', 'LineWidth',2,'Color','#4E79A7');
hold on;
xline(120, '--k', 'N=120', 'FontSize', 10, 'LineWidth', 1.5);
yline(0.80,'--r','Power 80%','FontSize',10,'Color',"#DA4E6C");
xlabel('Number of Participants','FontSize',10);
ylabel('Power','FontSize',10);
title('Power Analysis on Exam Performance','FontSize',10);
grid on;

print(strcat('../../figures/simulation.png'), '-dpng', '-r600', fig);
