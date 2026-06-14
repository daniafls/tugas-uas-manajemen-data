#!/bin/bash

sisa_persen=$(df / | awk 'NR==2 {print 100 - $v}' v="%")

echo "Notifikasi: Space HDD Anda Tinggal $sisa_persen%"
