# Menggunakan image dasar Python versi slim yang ringan
FROM python:3.10-slim

# Menentukan folder kerja di dalam container
WORKDIR /app

# Menyalin file requirements terlebih dahulu untuk efisiensi cache Docker
COPY requirements.txt .

# Menginstal library python yang dibutuhkan
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin seluruh file project ke dalam container
COPY . .

# Membuka port 5000 di container
EXPOSE 5000

# Perintah untuk menjalankan aplikasi saat container dimulai
CMD ["python", "app.py"]