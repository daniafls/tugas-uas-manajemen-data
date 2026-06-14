import io
import base64
from flask import Flask
import pandas as pd
import matplotlib
# Menggunakan backend 'Agg' agar matplotlib bisa membuat gambar tanpa GUI (Antarmuka Grafis)
matplotlib.use('Agg')
import matplotlib.pyplot as plt

app = Flask(__name__)

@app.route('/')
def analisis_data():
    # 1. Membaca Data
    df = pd.read_csv('data.csv')
    
    # 2. Analisa Data Sederhana
    total_penjualan = df['Penjualan'].sum()
    rata_rata = df['Penjualan'].mean()
    
    # 3. Membuat Grafik
    plt.figure(figsize=(8, 4))
    plt.plot(df['Bulan'], df['Penjualan'], marker='o', color='b', linestyle='-')
    plt.title('Tren Penjualan Bulanan')
    plt.xlabel('Bulan')
    plt.ylabel('Jumlah Penjualan')
    plt.grid(True)
    
    # Memasukkan grafik ke dalam memori buffer (bukan disimpan sebagai file)
    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format='png', bbox_inches='tight')
    img_buffer.seek(0)
    plt.close()
    
    # Mengubah gambar menjadi format Base64 agar bisa langsung dirender HTML
    img_base64 = base64.b64encode(img_buffer.getvalue()).decode('utf-8')
    
    # 4. Menyusun Halaman HTML untuk Browser
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Aplikasi Analisa Data</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f4f4f9; }}
            .container {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1); max-width: 800px; margin: auto; }}
            h1 {{ color: #333; }}
            .stat-box {{ display: flex; gap: 20px; margin-bottom: 20px; }}
            .stat-card {{ background: #e2e8f0; padding: 15px; border-radius: 5px; flex: 1; text-align: center; }}
            .stat-card h3 {{ margin: 0; color: #4a5568; }}
            .stat-card p {{ font-size: 24px; font-weight: bold; margin: 10px 0 0 0; color: #2b6cb0; }}
            img {{ max-width: 100%; height: auto; margin-top: 20px; border: 1px solid #ddd; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Hasil Analisa Data Penjualan</h1>
            <hr>
            <div class="stat-box">
                <div class="stat-card">
                    <h3>Total Penjualan</h3>
                    <p>{total_penjualan}</p>
                </div>
                <div class="stat-card">
                    <h3>Rata-rata Penjualan</h3>
                    <p>{rata_rata:.2f}</p>
                </div>
            </div>
            <h3>Visualisasi Tren:</h3>
            <img src="data:image/png;base64,{img_base64}" alt="Grafik Penjualan">
        </div>
    </body>
    </html>
    """
    return html_content

if __name__ == '__main__':
    # Flask berjalan di port 5000 dan mendengarkan semua interface (0.0.0.0) agar bisa diakses dari luar Docker
    app.run(host='0.0.0.0', port=5000)