# Email Spam Classifier - Naive Bayes

Aplikasi GUI untuk klasifikasi email spam menggunakan algoritma **Naive Bayes**. Aplikasi ini adalah implementasi dari studi kasus klasifikasi email yang menggunakan PyQt5.

## 📋 Deskripsi Proyek

Aplikasi ini mengimplementasikan algoritma **Naive Bayes Classifier** untuk menentukan apakah sebuah email adalah spam atau bukan. Sistem menganalisis 4 fitur utama:
- **Promo**: Email mengandung konten promosi
- **Diskon**: Email mengandung penawaran diskon
- **Gratis**: Email menawarkan sesuatu secara gratis
- **Link**: Email mengandung link mencurigakan

Dataset training terdiri dari 20 sampel email dengan label kelas (Spam/Tidak Spam).

## 🎯 Fitur Utama

✅ **Visualisasi Dataset**: Tampilan tabel dari 20 data training  
✅ **Input Data Uji**: Form interaktif untuk memasukkan fitur email yang akan diklasifikasi  
✅ **Perhitungan Naive Bayes**: Kalkulasi otomatis probabilitas prior, likelihood, dan posterior  
✅ **Hasil Terperinci**: Output menampilkan seluruh proses perhitungan step-by-step  
✅ **Interface GUI**: Antarmuka user-friendly menggunakan PyQt5  

## 📦 Requirements

- Python 3.6+
- PyQt5 == 5.15.11
- PyQt5-Qt5 == 5.15.2
- PyQt5_sip == 12.18.0

## 🚀 Cara Menggunakan

### 1. Setup Environment (Pertama Kali)

#### Untuk Windows:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Menjalankan Aplikasi

#### Untuk Windows:
```bash
venv\Scripts\activate
python main.py
```

### 3. Menggunakan Aplikasi

1. **Lihat Dataset**: Tabel di bagian atas menampilkan 20 data training
2. **Input Data Uji**: Pilih nilai untuk setiap fitur (Promo, Diskon, Gratis, Link)
   - Default: Promo=Ya, Diskon=Tidak, Gratis=Ya, Link=Ya
3. **Klik "Hitung Naive Bayes"**: Aplikasi akan menghitung probabilitas
4. **Lihat Hasil**: Output menampilkan:
   - Probabilitas Prior untuk setiap kelas
   - Likelihood (probabilitas kondisional) untuk setiap fitur
   - Posterior Probability
   - Klasifikasi akhir (Spam/Tidak Spam)

## 📊 Contoh Output

```
DATA UJI: Promo=Ya, Diskon=Tidak, Gratis=Ya, Link=Ya
------------------------------------------------------------

1. PROBABILITAS PRIOR
   P(Spam)       = 10/20 = 0.50
   P(Tidak Spam) = 10/20 = 0.50

2. LIKELIHOOD (Kondisional)
   Untuk Kelas = Spam:
   - P(Promo=Ya | Spam)   = 8/10 = 0.80
   - P(Diskon=Tidak | Spam) = 2/10 = 0.20
   - P(Gratis=Ya | Spam) = 7/10 = 0.70
   - P(Link=Ya | Spam)     = 8/10 = 0.80

   ...

3. POSTERIOR PROBABILITY
   P(X | Spam) * P(Spam)             = 0.80 * 0.20 * 0.70 * 0.80 * 0.50
                                     = 0.04480

   ...

4. KESIMPULAN / ANALISIS HASIL
   Nilai Posterior 'Spam' (0.04480) LEBIH BESAR dari 'Tidak Spam' (0.00150).
   Maka, data uji tersebut diklasifikasikan sebagai: >>> SPAM <<<
```

## 📁 Struktur Proyek

```
email_spam/
├── main.py              # File utama aplikasi
├── requirements.txt     # List dependencies
├── setup.sh            # Script setup environment (Linux/macOS)
├── run.sh              # Script untuk menjalankan aplikasi (Linux/macOS)
├── README.md           # Dokumentasi proyek
└── venv/               # Virtual environment (dibuat saat setup)
```

## 🔧 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'PyQt5'"
**Solusi**: Jalankan `pip install -r requirements.txt` untuk menginstal semua dependencies

### Error: "cannot import name 'QApplication'"
**Solusi**: Pastikan PyQt5 terinstall dengan benar. Coba: `pip install --upgrade PyQt5`

### Error: "Cannot connect to X server" (Linux)
**Solusi**: Jika menggunakan SSH atau headless system, Anda perlu display server. Coba gunakan Xvfb atau remote desktop.

## 📚 Algoritma Naive Bayes

Naive Bayes adalah algoritma klasifikasi probabilistik yang:
1. Menghitung probabilitas prior untuk setiap kelas
2. Menghitung probabilitas likelihood fitur dalam setiap kelas
3. Menggunakan Bayes Theorem untuk menghitung posterior probability
4. Mengklasifikasikan data ke kelas dengan posterior probability tertinggi

**Formula**:
```
P(Class|Features) = P(Class) * P(Feature1|Class) * P(Feature2|Class) * ... / P(Features)
```

## 👨‍💼 Informasi Kontak

Untuk pertanyaan atau laporan bug, silakan hubungi tim pengembang.

## 📄 Lisensi

Project ini adalah studi kasus untuk keperluan akademik.

---

**Catatan**: Aplikasi ini menggunakan dataset yang di-hardcode (embedded dalam kode). Jika ingin menggunakan dataset eksternal, silakan modifikasi bagian loading data di `main.py`.
