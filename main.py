import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QComboBox, QPushButton, 
                             QTableWidget, QTableWidgetItem, QTextEdit, QHeaderView)
from PyQt5.QtCore import Qt

class NaiveBayesApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Naive Bayes Classifier - Email Spam (Studi Kasus 3)")
        self.resize(800, 700)

        # Dataset Studi Kasus 3 (Hardcoded)
        self.dataset = [
            {"Promo": "Ya", "Diskon": "Ya", "Gratis": "Ya", "Link": "Ya", "Spam": "Spam"},
            {"Promo": "Ya", "Diskon": "Tidak", "Gratis": "Ya", "Link": "Ya", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Ya", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
            {"Promo": "Tidak", "Diskon": "Tidak", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
            {"Promo": "Ya", "Diskon": "Ya", "Gratis": "Tidak", "Link": "Ya", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Ya", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
            {"Promo": "Ya", "Diskon": "Ya", "Gratis": "Ya", "Link": "Tidak", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Tidak", "Gratis": "Tidak", "Link": "Ya", "Spam": "Tidak Spam"},
            {"Promo": "Ya", "Diskon": "Tidak", "Gratis": "Ya", "Link": "Ya", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Ya", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
            {"Promo": "Ya", "Diskon": "Ya", "Gratis": "Ya", "Link": "Ya", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Tidak", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
            {"Promo": "Ya", "Diskon": "Ya", "Gratis": "Tidak", "Link": "Ya", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Ya", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
            {"Promo": "Ya", "Diskon": "Tidak", "Gratis": "Ya", "Link": "Ya", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Tidak", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
            {"Promo": "Ya", "Diskon": "Ya", "Gratis": "Ya", "Link": "Ya", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Ya", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
            {"Promo": "Ya", "Diskon": "Ya", "Gratis": "Ya", "Link": "Tidak", "Spam": "Spam"},
            {"Promo": "Tidak", "Diskon": "Tidak", "Gratis": "Tidak", "Link": "Tidak", "Spam": "Tidak Spam"},
        ]

        self.initUI()

    def initUI(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout(main_widget)

        # 1. Tabel Dataset
        layout.addWidget(QLabel("<b>Dataset Email Spam (20 Data Training):</b>"))
        self.table = QTableWidget(len(self.dataset), 5)
        self.table.setHorizontalHeaderLabels(["Promo", "Diskon", "Gratis", "Link", "Class (Spam)"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        for row, data in enumerate(self.dataset):
            self.table.setItem(row, 0, QTableWidgetItem(data["Promo"]))
            self.table.setItem(row, 1, QTableWidgetItem(data["Diskon"]))
            self.table.setItem(row, 2, QTableWidgetItem(data["Gratis"]))
            self.table.setItem(row, 3, QTableWidgetItem(data["Link"]))
            self.table.setItem(row, 4, QTableWidgetItem(data["Spam"]))
        
        layout.addWidget(self.table)

        # 2. Form Input Data Uji
        layout.addWidget(QLabel("<b>Masukkan Data Uji:</b>"))
        input_layout = QHBoxLayout()

        self.cb_promo = QComboBox(); self.cb_promo.addItems(["Ya", "Tidak"])
        self.cb_diskon = QComboBox(); self.cb_diskon.addItems(["Ya", "Tidak"])
        self.cb_gratis = QComboBox(); self.cb_gratis.addItems(["Ya", "Tidak"])
        self.cb_link = QComboBox(); self.cb_link.addItems(["Ya", "Tidak"])

        # Set default value sesuai soal UAS: Promo=Ya, Diskon=Tidak, Gratis=Ya, Link=Ya
        self.cb_promo.setCurrentText("Ya")
        self.cb_diskon.setCurrentText("Tidak")
        self.cb_gratis.setCurrentText("Ya")
        self.cb_link.setCurrentText("Ya")

        input_layout.addWidget(QLabel("Promo:"))
        input_layout.addWidget(self.cb_promo)
        input_layout.addWidget(QLabel("Diskon:"))
        input_layout.addWidget(self.cb_diskon)
        input_layout.addWidget(QLabel("Gratis:"))
        input_layout.addWidget(self.cb_gratis)
        input_layout.addWidget(QLabel("Link:"))
        input_layout.addWidget(self.cb_link)

        layout.addLayout(input_layout)

        # 3. Tombol Hitung
        self.btn_hitung = QPushButton("Hitung Naive Bayes")
        self.btn_hitung.clicked.connect(self.hitung_naive_bayes)
        layout.addWidget(self.btn_hitung)

        # 4. Area Output Hasil
        layout.addWidget(QLabel("<b>Hasil Perhitungan & Analisis:</b>"))
        self.output_area = QTextEdit()
        self.output_area.setReadOnly(True)
        self.output_area.setStyleSheet("font-family: monospace;")
        layout.addWidget(self.output_area)

    def hitung_naive_bayes(self):
        test_promo = self.cb_promo.currentText()
        test_diskon = self.cb_diskon.currentText()
        test_gratis = self.cb_gratis.currentText()
        test_link = self.cb_link.currentText()

        total_data = len(self.dataset)
        
        # Hitung jumlah per kelas
        count_spam = sum(1 for d in self.dataset if d["Spam"] == "Spam")
        count_tidak = sum(1 for d in self.dataset if d["Spam"] == "Tidak Spam")

        # 1. Probabilitas Prior
        prior_spam = count_spam / total_data
        prior_tidak = count_tidak / total_data

        # Fungsi bantuan untuk menghitung likelihood
        def get_likelihood(feature, value, target_class):
            count_feature = sum(1 for d in self.dataset if d[feature] == value and d["Spam"] == target_class)
            target_total = count_spam if target_class == "Spam" else count_tidak
            return count_feature / target_total, count_feature, target_total

        # 2. Hitung Likelihood
        like_promo_spam, c1_s, t_s = get_likelihood("Promo", test_promo, "Spam")
        like_diskon_spam, c2_s, _ = get_likelihood("Diskon", test_diskon, "Spam")
        like_gratis_spam, c3_s, _ = get_likelihood("Gratis", test_gratis, "Spam")
        like_link_spam, c4_s, _ = get_likelihood("Link", test_link, "Spam")

        like_promo_tidak, c1_t, t_t = get_likelihood("Promo", test_promo, "Tidak Spam")
        like_diskon_tidak, c2_t, _ = get_likelihood("Diskon", test_diskon, "Tidak Spam")
        like_gratis_tidak, c3_t, _ = get_likelihood("Gratis", test_gratis, "Tidak Spam")
        like_link_tidak, c4_t, _ = get_likelihood("Link", test_link, "Tidak Spam")

        # 3. Hitung Posterior Probability
        posterior_spam = prior_spam * like_promo_spam * like_diskon_spam * like_gratis_spam * like_link_spam
        posterior_tidak = prior_tidak * like_promo_tidak * like_diskon_tidak * like_gratis_tidak * like_link_tidak

        # Penentuan Kelas
        kesimpulan = "Spam" if posterior_spam > posterior_tidak else "Tidak Spam"

        # Format Output
        hasil = f"DATA UJI: Promo={test_promo}, Diskon={test_diskon}, Gratis={test_gratis}, Link={test_link}\n"
        hasil += "-"*60 + "\n"
        
        hasil += "1. PROBABILITAS PRIOR\n"
        hasil += f"   P(Spam)       = {count_spam}/{total_data} = {prior_spam:.2f}\n"
        hasil += f"   P(Tidak Spam) = {count_tidak}/{total_data} = {prior_tidak:.2f}\n\n"

        hasil += "2. LIKELIHOOD (Kondisional)\n"
        hasil += "   Untuk Kelas = Spam:\n"
        hasil += f"   - P(Promo={test_promo} | Spam)   = {c1_s}/{t_s} = {like_promo_spam:.2f}\n"
        hasil += f"   - P(Diskon={test_diskon} | Spam) = {c2_s}/{t_s} = {like_diskon_spam:.2f}\n"
        hasil += f"   - P(Gratis={test_gratis} | Spam) = {c3_s}/{t_s} = {like_gratis_spam:.2f}\n"
        hasil += f"   - P(Link={test_link} | Spam)     = {c4_s}/{t_s} = {like_link_spam:.2f}\n\n"

        hasil += "   Untuk Kelas = Tidak Spam:\n"
        hasil += f"   - P(Promo={test_promo} | Tidak Spam)   = {c1_t}/{t_t} = {like_promo_tidak:.2f}\n"
        hasil += f"   - P(Diskon={test_diskon} | Tidak Spam) = {c2_t}/{t_t} = {like_diskon_tidak:.2f}\n"
        hasil += f"   - P(Gratis={test_gratis} | Tidak Spam) = {c3_t}/{t_t} = {like_gratis_tidak:.2f}\n"
        hasil += f"   - P(Link={test_link} | Tidak Spam)     = {c4_t}/{t_t} = {like_link_tidak:.2f}\n\n"

        hasil += "3. POSTERIOR PROBABILITY\n"
        hasil += f"   P(X | Spam) * P(Spam)             = {like_promo_spam:.2f} * {like_diskon_spam:.2f} * {like_gratis_spam:.2f} * {like_link_spam:.2f} * {prior_spam:.2f}\n"
        hasil += f"                                     = {posterior_spam:.5f}\n\n"
        
        hasil += f"   P(X | Tidak Spam) * P(Tidak Spam) = {like_promo_tidak:.2f} * {like_diskon_tidak:.2f} * {like_gratis_tidak:.2f} * {like_link_tidak:.2f} * {prior_tidak:.2f}\n"
        hasil += f"                                     = {posterior_tidak:.5f}\n\n"

        hasil += "4. KESIMPULAN / ANALISIS HASIL\n"
        hasil += f"   Nilai Posterior 'Spam' ({posterior_spam:.5f}) {'LEBIH BESAR' if posterior_spam > posterior_tidak else 'LEBIH KECIL'} dari 'Tidak Spam' ({posterior_tidak:.5f}).\n"
        hasil += f"   Maka, data uji tersebut diklasifikasikan sebagai: >>> {kesimpulan.upper()} <<<\n"

        self.output_area.setText(hasil)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = NaiveBayesApp()
    window.show()
    sys.exit(app.exec_())