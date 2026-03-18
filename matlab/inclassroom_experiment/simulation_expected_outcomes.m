%% Dummy Data Simulation – Classroom vs Online Expectations
rng(1);

n = 120;
N = 460;
%% ---------------- USER CONTROLS ----------------
jitterAmount = 0.5;

% ---- Classroom Parameters ----
quiz_control_mean_classroom  = 6;
quiz_treated_mean_classroom  = 9;

intrin_motiv_control_mean_classroom  = 70;
intrin_motiv_treated_mean_classroom  = 77;

effort_control_mean_classroom  = 70;
effort_treated_mean_classroom  = 77;

cogload_control_mean_classroom  = 77;
cogload_treated_mean_classroom  = 70;

isc_control_mean_classroom   = 0.45;
isc_treated_mean_classroom   = 0.62;

% ---- Online Parameters (smaller effects, noisier) ----
quiz_control_mean_online     = 6;
quiz_treated_mean_online     = 10;

intrin_motiv_control_mean_online     = 70;
intrin_motiv_treated_mean_online     = 78;

effort_control_mean_online     = 70;
effort_treated_mean_online     = 78;

cogload_control_mean_online     = 70;
cogload_treated_mean_online     = 71;

isc_control_mean_online      = 0.36;
isc_treated_mean_online      = 0.39;

%% ---------------- QUIZ PERFORMANCE ----------------
quiz_control_classroom = normrnd(quiz_control_mean_classroom, 4, [n 1]);
quiz_control_classroom = quiz_control_classroom./max(quiz_control_classroom);
quiz_control_classroom = 10*quiz_control_classroom;
quiz_control_classroom(quiz_control_classroom < 0) = 0;

quiz_treated_classroom = normrnd(quiz_treated_mean_classroom, 4, [n 1]);
quiz_treated_classroom = quiz_treated_classroom./max(quiz_treated_classroom);
quiz_treated_classroom = 10*quiz_treated_classroom;
quiz_treated_classroom(quiz_treated_classroom < 0) = 0;

quiz_control_online = normrnd(quiz_control_mean_online, 5, [N 1]);
quiz_control_online = quiz_control_online./max(quiz_control_online);
quiz_control_online = 10*quiz_control_online;
quiz_control_online(quiz_control_online < 0) = 0;

quiz_treated_online = normrnd(quiz_treated_mean_online, 5, [N 1]);
quiz_treated_online = quiz_treated_online./max(quiz_treated_online);
quiz_treated_online = 10*quiz_treated_online;
quiz_treated_online(quiz_treated_online < 0) = 0;

figure(1);
subplot(1,2,1);
% swarmchart(ones(n,1), quiz_control_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(2*ones(n,1), quiz_treated_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1, mean(quiz_control_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(2, mean(quiz_treated_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
title('Quiz Performance - Classroom');
set(gca,'XTick',[1 2],'XTickLabel',{'Control','Treated'});
ylabel('Score'); xlim([0.1 2.9]); ylim([-0.9, 10.9]); box on; hold off;

subplot(1,2,2);
% swarmchart(ones(N,1), quiz_control_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(2*ones(N,1), quiz_treated_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1, mean(quiz_control_online), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(2, mean(quiz_treated_online), 'k+', 'MarkerSize',12,'LineWidth',2);
title('Quiz Performance - Online');
set(gca,'XTick',[1 2],'XTickLabel',{'Control','Treated'});
ylabel('Score'); xlim([0.5 2.5]); ylim([-0.9, 10.9]); box on; hold off;

print(gcf, '../../../figures/quiz_prediction.png', '-dpng', '-r300')

%% ---------------- MOTIVATION AND EFFORT ----------------
% --- motivation
intrin_motiv_control_classroom = normrnd(intrin_motiv_control_mean_classroom, 4, [n 1]);
intrin_motiv_control_classroom = intrin_motiv_control_classroom./max(intrin_motiv_control_classroom);
intrin_motiv_control_classroom = 84*intrin_motiv_control_classroom;
intrin_motiv_control_classroom(intrin_motiv_control_classroom < 12) = 12;
intrin_motiv_control_classroom(intrin_motiv_control_classroom > 84) = 84;

intrin_motiv_treated_classroom = normrnd(intrin_motiv_treated_mean_classroom, 4, [n 1]);
intrin_motiv_treated_classroom = intrin_motiv_treated_classroom./max(intrin_motiv_treated_classroom);
intrin_motiv_treated_classroom = 84*intrin_motiv_treated_classroom;
intrin_motiv_treated_classroom(intrin_motiv_treated_classroom < 12) = 12;
intrin_motiv_treated_classroom(intrin_motiv_treated_classroom > 84) = 84;

intrin_motiv_control_online = normrnd(intrin_motiv_control_mean_online, 5, [N 1]);
intrin_motiv_control_online = intrin_motiv_control_online./max(intrin_motiv_control_online);
intrin_motiv_control_online = 84*intrin_motiv_control_online;
intrin_motiv_control_online(intrin_motiv_control_online < 12) = 12;
intrin_motiv_control_online(intrin_motiv_control_online > 84) = 84;

intrin_motiv_treated_online = normrnd(intrin_motiv_treated_mean_online, 5, [N 1]);
intrin_motiv_treated_online = intrin_motiv_treated_online./max(intrin_motiv_treated_online);
intrin_motiv_treated_online = 84*intrin_motiv_treated_online;
intrin_motiv_treated_online(intrin_motiv_treated_online < 12) = 12;
intrin_motiv_treated_online(intrin_motiv_treated_online > 84) = 84;

% --- effort
effort_control_classroom = normrnd(effort_control_mean_classroom, 4, [n 1]);
effort_control_classroom = effort_control_classroom./max(effort_control_classroom);
effort_control_classroom = 84*effort_control_classroom;
effort_control_classroom(effort_control_classroom < 12) = 12;
effort_control_classroom(effort_control_classroom > 84) = 84;

effort_treated_classroom = normrnd(effort_treated_mean_classroom, 4, [n 1]);
effort_treated_classroom = effort_treated_classroom./max(effort_treated_classroom);
effort_treated_classroom = 84*effort_treated_classroom;
effort_treated_classroom(effort_treated_classroom < 12) = 12;
effort_treated_classroom(effort_treated_classroom > 84) = 84;

effort_control_online = normrnd(effort_control_mean_online, 5, [N 1]);
effort_control_online = effort_control_online./max(effort_control_online);
effort_control_online = 84*effort_control_online;
effort_control_online(effort_control_online < 12) = 12;
effort_control_online(effort_control_online > 84) = 84;

effort_treated_online = normrnd(effort_treated_mean_online, 5, [N 1]);
effort_treated_online = effort_treated_online./max(effort_treated_online);
effort_treated_online = 84*effort_treated_online;
effort_treated_online(effort_treated_online < 12) = 12;
effort_treated_online(effort_treated_online > 84) = 84;

% --- cogload
cogload_control_classroom = normrnd(cogload_control_mean_classroom, 4, [n 1]);
cogload_control_classroom = cogload_control_classroom./max(cogload_control_classroom);
cogload_control_classroom = 84*cogload_control_classroom;
cogload_control_classroom(cogload_control_classroom < 12) = 12;
cogload_control_classroom(cogload_control_classroom > 84) = 84;

cogload_treated_classroom = normrnd(cogload_treated_mean_classroom, 4, [n 1]);
cogload_treated_classroom = cogload_treated_classroom./max(cogload_treated_classroom);
cogload_treated_classroom = 84*cogload_treated_classroom;
cogload_treated_classroom(cogload_treated_classroom < 12) = 12;
cogload_treated_classroom(cogload_treated_classroom > 84) = 84;

cogload_control_online = normrnd(cogload_control_mean_online, 5, [N 1]);
cogload_control_online = cogload_control_online./max(cogload_control_online);
cogload_control_online = 84*cogload_control_online;
cogload_control_online(cogload_control_online < 12) = 12;
cogload_control_online(cogload_control_online > 84) = 84;

cogload_treated_online = normrnd(cogload_treated_mean_online, 5, [N 1]);
cogload_treated_online = cogload_treated_online./max(cogload_treated_online);
cogload_treated_online = 84*cogload_treated_online;
cogload_treated_online(cogload_treated_online < 12) = 12;
cogload_treated_online(cogload_treated_online > 84) = 84;

figure(2);
subplot(3,2,1);
% swarmchart(1.2*ones(n,1), intrin_motiv_control_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(1.8*ones(n,1), intrin_motiv_treated_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1.2, mean(intrin_motiv_control_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(1.8, mean(intrin_motiv_treated_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
title('Motivation - Classroom');
set(gca,'XTick',[1.2 1.8],'XTickLabel',{'Control','Treated'});
ylabel('Score'); xlim([0.9 2.1]); box on; hold off;

subplot(3,2,2);
% swarmchart(1.2*ones(N,1), intrin_motiv_control_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(1.8*ones(N,1), intrin_motiv_treated_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1.2, mean(intrin_motiv_control_online), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(1.8, mean(intrin_motiv_treated_online), 'k+', 'MarkerSize',12,'LineWidth',2);
title('Motivation - Online');
set(gca,'XTick',[1.2 1.8],'XTickLabel',{'Control','Treated'});
ylabel('Score'); xlim([0.9 2.1]); box on; hold off;

subplot(3,2,3);
% swarmchart(1.2*ones(n,1), effort_control_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(1.8*ones(n,1), effort_treated_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1.2, mean(effort_control_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(1.8, mean(effort_treated_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
title('Effort - Classroom');
set(gca,'XTick',[1.2 1.8],'XTickLabel',{'Control','Treated'});
ylabel('Score'); xlim([0.9 2.1]); box on; hold off;

subplot(3,2,4);
% swarmchart(1.2*ones(N,1), effort_control_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(1.8*ones(N,1), effort_treated_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1.2, mean(effort_control_online), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(1.8, mean(effort_treated_online), 'k+', 'MarkerSize',12,'LineWidth',2);
title('Effort - Online');
set(gca,'XTick',[1.2 1.8],'XTickLabel',{'Control','Treated'});
ylabel('Score'); xlim([0.9 2.1]); box on; hold off;

subplot(3,2,5);
% swarmchart(1.2*ones(n,1), cogload_control_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(1.8*ones(n,1), cogload_treated_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1.2, mean(cogload_control_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(1.8, mean(cogload_treated_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
title('Cognitive Load - Classroom');
set(gca,'XTick',[1.2 1.8],'XTickLabel',{'Control','Treated'});
ylabel('Score'); xlim([0.9 2.1]); box on; hold off;

subplot(3,2,6);
% swarmchart(1.2*ones(N,1), cogload_control_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(1.8*ones(N,1), cogload_treated_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1.2, mean(cogload_control_online), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(1.8, mean(cogload_treated_online), 'k+', 'MarkerSize',12,'LineWidth',2);
title('Cognitive Load - Online');
set(gca,'XTick',[1.2 1.8],'XTickLabel',{'Control','Treated'});
ylabel('Score'); xlim([0.9 2.1]); box on; hold off;

print(gcf, '../../../figures/motivation_effort_cogload_prediction.png', '-dpng', '-r300')

%% ---------------- ISC / ENGAGEMENT ----------------
isc_control_classroom = normrnd(isc_control_mean_classroom, 0.3, [n 1]);
isc_treated_classroom = normrnd(isc_treated_mean_classroom, 0.3, [n 1]);

isc_control_online = normrnd(isc_control_mean_online, 0.2, [N 1]);
isc_treated_online = normrnd(isc_treated_mean_online, 0.2, [N 1]);

figure(3);
subplot(1,2,1);
% swarmchart(ones(n,1), isc_control_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(2*ones(n,1), isc_treated_classroom, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1, mean(isc_control_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(2, mean(isc_treated_classroom), 'k+', 'MarkerSize',12,'LineWidth',2);
%title('Performance (Classroom Study)');
xlabel('ISC')
title('Classroom')
ylabel('Performance');
ylim([-0.5 10.5]);
xlim([0.95 1.05]); box on; hold off;

subplot(1,2,2);
% swarmchart(ones(N,1), isc_control_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount); hold on;
% swarmchart(2*ones(N,1), isc_treated_online, 'filled', ...
%     'XJitter','density','XJitterWidth',jitterAmount);
% plot(1, mean(isc_control_online), 'k+', 'MarkerSize',12,'LineWidth',2);
% plot(2, mean(isc_treated_online), 'k+', 'MarkerSize',12,'LineWidth',2);
xlabel('ISC')
title('Online')
ylabel('Performance');
ylim([-0.5 10.5]);
xlim([0.95 1.05]); box on; hold off;

print(gcf, '../../../figures/isc_prediction.png', '-dpng', '-r300')