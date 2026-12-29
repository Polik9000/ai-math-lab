#!/bin/bash
# run2.sh n [casti]: secte pres pocet radku v (nejvys 3n; ruzne radky => v<=2n)
n=$1; P=${2:-1}; F=${FILTER:-./filter}
if [ $n = 0 ]; then echo "0 1"; exit; fi
for v in $(seq 1 $((2*n))); do for r in $(seq 0 $((P-1))); do echo "$v $r"; done; done |
 xargs -P 4 -L 1 sh -c 'nauty-genbg -q -z -d3:1 -D3:'$n' '$n' $0 '$((3*n)):$((3*n))' $1/'$P' 2>/dev/null | '$F' '$n |
 awk -v n=$n '{s+=$1} END{print n, s}'
