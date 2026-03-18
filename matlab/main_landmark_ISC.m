clc; clear; close all;
addpath('./')

% === CONFIG ===
resultsDir = '../../data/results/';
cacheFile = fullfile(resultsDir, 'cached_landmarks.mat');
videoDuration = 5.48 * 60; % seconds
targetFs = 200;            % Hz
visualize = false;

% === STEP 1: Load data ===
[T_landmarks, T_blendshapes] = loadLandmarkData(resultsDir, cacheFile);

% === STEP 2: Preprocess & resample ===
T_landmarks_resampled = preprocessLandmarks(T_landmarks, videoDuration, targetFs, visualize);

% === STEP 3: Compute ISC ===
ISC_results = computeISC(T_landmarks_resampled, targetFs);

% Save results
save('ISC_results.mat', 'ISC_results');