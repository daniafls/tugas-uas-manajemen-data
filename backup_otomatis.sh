#!/bin/bash
tar -czf /backup/backup_data_$(date +%F_%H%M%S).tar.gz -C /mnt/disk_baru .
