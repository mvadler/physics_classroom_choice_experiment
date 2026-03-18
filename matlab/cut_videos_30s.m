% List of video file names
videoFiles = {
    '..\..\data\selfreport\videos\Fluids, Buoyancy, and Archimedes Principle_w_dots_back.mp4';
};

% Output folder for trimmed videos
outputFolder = '..\..\data\selfreport\videos\trimmed_videos';
if ~exist(outputFolder, 'dir')
    mkdir(outputFolder);
end

% Desired duration of the trimmed clip (in seconds)
clipDuration = 20;

for i = 1:length(videoFiles)
    videoPath = videoFiles{i};
    
    % Get total duration
    v = VideoReader(videoPath);
    totalDuration = v.Duration;
    
    % Check if video is long enough
    if totalDuration < clipDuration
        warning('Video "%s" is shorter than %d seconds. Skipping.', videoPath, clipDuration);
        continue;
    end
    
    % Start time for the 20-second middle segment
    startTime = (totalDuration - clipDuration + 30) / 2;

    % Output filename
    [~, name, ~] = fileparts(videoPath);
    outputFile = fullfile(outputFolder, [name '_trimmed.mp4']);
    
    % FFmpeg path
    ffmpegPath = 'C:\ffmpeg\bin\ffmpeg.exe';
    
    % ✅ Re-encode instead of copying
    cmd = sprintf(['"%s" -ss %.2f -i "%s" -t %.2f ' ...
                   '-c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart -y "%s"'], ...
                   ffmpegPath, startTime, videoPath, clipDuration, outputFile);
    
    % Run FFmpeg command
    status = system(cmd);
    
    if status == 0
        fprintf('✅ Trimmed and re-encoded video saved to: %s\n', outputFile);
    else
        warning('❌ FFmpeg failed for file: %s\n', videoPath);
    end
end
