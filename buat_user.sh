#!/bin/bash

if [ ! -f nama_user.txt ]; then
    echo "File nama_user.txt tidak ditemukan!"
    exit 1
fi

while reply= read -r user || [-n "$user" ]; do
    user=$(echo "$user" | xargs)

    if [ -n "$user" ]; then
        useradd -m -s /bin/bash "$user"

        password="${user}@123"
        echo "$user:$password" | chpasswd

        echo "User $user berhasil dibuat dengan password: $password"
    fi
done < nama_user.txt
