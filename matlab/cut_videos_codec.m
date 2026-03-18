% Path to the problematic video
videoPath = '..\..\data\selfreport\videos\Free fall and gravity_w_dots_back.avi';

% Output folder
outputFolder = '..\..\data\selfreport\videos\trimmed_videos\Free fall and gravity_w_dots_back_trimmed_videos';
if ~exist(outputFolder, 'dir')
    mkdir(outputFolder);
end

% Desired clip duration (seconds)
clipDuration = 20;

v = VideoReader(videoPath);
totalDuration = v.Duration;

startTime = (totalDuration - clipDuration) / 2; % exact middle

[~, name, ~] = fileparts(videoPath);
outputFile = fullfile(outputFolder, [name '_trimmed_fixed.mp4']);

ffmpegPath = 'C:\ffmpeg\bin\ffmpeg.exe';

% 🚀 Full re-encode (no stream copy)
cmd = sprintf(['"%s" -ss %.2f -i "%s" -t %.2f ' ...
               '-vf "scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p" ' ...
               '-c:v libx264 -crf 23 -preset slow -c:a aac -movflags +faststart -y "%s"'], ...
               ffmpegPath, startTime, videoPath, clipDuration, outputFile);

status = system(cmd);

if status == 0
    fprintf('✅ Fully re-encoded and fixed video saved to: %s\n', outputFile);
else
    warning('❌ FFmpeg failed for file: %s\n', videoPath);
end
