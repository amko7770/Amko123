# bash ../krimi/test.sh <sekunden>: Seite bauen, Geraeusche, Testbilder als test.jpg
rm -f t_*.jpg; python3 ../krimi/build.py $1 && { "${PY:-python3}" sfx.py & node r.js test & wait; ffmpeg -v error -y -i t_%02d.jpg -vf scale=290:-1,tile=10x4 -frames:v 1 test.jpg; }
