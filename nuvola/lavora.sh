#!/bin/bash
# un computer di GitHub: prepara Blender, gira le riprese del suo gruppo, manda i fotogrammi nella pagina «filmati»
exec 2>&1
python3 nuvola/serve.py "$LAVORO"; [ $? -eq 3 ] && { echo 'tutto già fatto'; exit 0; }
sudo mkdir -p /home/claude && sudo ln -sfn "$PWD" /home/claude/corso && sudo chown -h "$(id -u)" /home/claude/corso
sudo apt-get update -qq >/dev/null; sudo apt-get install -y -qq libxrender1 libxxf86vm1 libxfixes3 libxi6 libxkbcommon0 libsm6 libice6 libgl1 libegl1 libgomp1 libcairo2 fonts-inter >/dev/null || true
sudo cp -rn nuvola/caratteri/* /usr/share/fonts/ || true
PY=$(ls -d /opt/hostedtoolcache/Python/3.13*/x64/bin/python3 2>/dev/null | sort -V | tail -1)
if [ -z "$PY" ]; then curl -LsSf https://astral.sh/uv/install.sh | sh; ~/.local/bin/uv python install 3.13; PY=$(~/.local/bin/uv python find 3.13); fi
$PY -m venv /tmp/amb && . /tmp/amb/bin/activate
pip install -q bpy==5.3.1 numpy scipy opencv-contrib-python-headless pillow scikit-image shapely cairocffi pysplashsurf || exit 1
for f in fabbrica/scene/*.xz; do xz -dkf "$f"; done; mkdir -p blender_prova/tmp blender_prova/fot blender_prova/fot_bozza
cd blender_prova; for f in c/*.c; do gcc -O3 -march=x86-64-v3 -fno-math-errno -shared -fPIC -o "${f%.c}.so" "$f" -lm || exit 1; done; cd ..
nproc; free -m | head -2; python3 nuvola/gira.py "$LAVORO"
