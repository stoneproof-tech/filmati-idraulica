#!/bin/bash
# sul computer di GitHub: calcola una volta sola l'acqua dentro il sifone tagliato (acqua/sezione.c), uguale su tutti i computer
cd /home/claude/corso/acqua; exec 9>/tmp/sez.lucchetto; flock 9
[ -f part/sez/0200.bin ] && exit 0
mkdir -p part && gcc -O3 -march=x86-64-v3 -fno-math-errno -o sezione sezione.c -lm && python3 scena_sez.py
