# bash fertig.sh <sekunden> <ausgabe.mp4> : rendern, mischen (ohne Musik), pruefen
set -e; E=$1; rm -f f/*.jpg
for k in 0 1 2 3; do node r.js full $k 4 & done; wait; n=$(ls f | wc -l); echo "Bilder $n"
ffmpeg -v error -y -framerate 30 -i f/%05d.jpg -i voice.mp3 -i sfx.wav -filter_complex "[1:a]aresample=48000,aformat=channel_layouts=mono,apad=whole_dur=$E[v];[2:a]volume=0.45[s];[v][s]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]" -map 0:v -map "[a]" -c:v libx264 -preset veryfast -crf 22 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $E $2
ffprobe -v error -show_entries stream=codec_name,width,height:format=duration,size -of compact $2
ffmpeg -hide_banner -i $2 -vn -af volumedetect -f null - 2>&1 | grep max_vol &
ffmpeg -v error -y -i $2 -vf "fps=1/2,scale=200:-1,tile=11x3" -frames:v 1 blatt.jpg & wait
