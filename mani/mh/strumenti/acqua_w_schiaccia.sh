# schiaccia l'acqua della bacinella nel water: f04_mh -> f04_mhq
sed -e "s/('unico1h','unico2h')/('f04_mh',)/" /home/claude/corso/mani/mh/strumenti/acqua13_schiaccia.py > /tmp/sw.py; python3 /tmp/sw.py
