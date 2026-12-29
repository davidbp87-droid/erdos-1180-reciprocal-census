#!/bin/sh
set -e
cd "$(dirname "$0")"
gcc -O2 -o census census.c -lm
./census 2 3 20002 /tmp/regen2.csv
head -n "$(wc -l < /tmp/regen2.csv)" data/eps1_2.csv > /tmp/shipped2.csv
diff -q /tmp/regen2.csv /tmp/shipped2.csv
./census 3 3 20002 /tmp/regen3.csv
head -n "$(wc -l < /tmp/regen3.csv)" data/eps1_3.csv > /tmp/shipped3.csv
diff -q /tmp/regen3.csv /tmp/shipped3.csv
./census 2 99999989 99999989 /tmp/spot.csv
grep -q "99999989,9999,3,9999;39363759;99999989" /tmp/spot.csv
python3 verify.py
echo "run.sh PASS"
