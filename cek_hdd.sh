#!/bin/bash

persen_terpakai=$(df / | tail -1 | awk '{print $5}' | sed 's/%//')

sisa_space=$((100 - persen_terpakai))

echo "space hdd anda tinggal $sisa_space%"
