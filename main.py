import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QFormLayout, QLabel, QComboBox, QPushButton, 
                             QTableWidget, QTableWidgetItem, QTextEdit, QHeaderView,
                             QGroupBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class NaiveBayesApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Naive Bayes Classifier - Email Spam")
        self.resize(900, 750)

        # Dataset Studi Kasus 3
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
        
        main_layout = QVBoxLayout(main_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)

        title_label = QLabel("Aplikasi Klasifikasi Naive Bayes")
        title_label.setFont(QFont("Segoe UI", 18, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)

        group_dataset = QGroupBox("Dataset Email Spam (20 Data Training)")
        layout_dataset = QVBoxLayout()
        self.table = QTableWidget(len(self.dataset), 5)
        self.table.setAlternatingRowColors(True)
        self.table.setHorizontalHeaderLabels(["Promo", "Diskon", "Gratis", "Link", "Class (Spam)"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        for row, data in enumerate(self.dataset):
            self.table.setItem(row, 0, QTableWidgetItem(data["Promo"]))
            self.table.setItem(row, 1, QTableWidgetItem(data["Diskon"]))
            self.table.setItem(row, 2, QTableWidgetItem(data["Gratis"]))
            self.table.setItem(row, 3, QTableWidgetItem(data["Link"]))
            self.table.setItem(row, 4, QTableWidgetItem(data["Spam"]))
        
        layout_dataset.addWidget(self.table)
        group_dataset.setLayout(layout_dataset)
        main_layout.addWidget(group_dataset, stretch=1)

        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(15)

        left_layout = QVBoxLayout()
        
        group_input = QGroupBox("Masukkan Data Uji")
        form_layout = QFormLayout()
        form_layout.setSpacing(10)

        self.cb_promo = QComboBox(); self.cb_promo.addItems(["Ya", "Tidak"])
        self.cb_diskon = QComboBox(); self.cb_diskon.addItems(["Ya", "Tidak"])
        self.cb_gratis = QComboBox(); self.cb_gratis.addItems(["Ya", "Tidak"])
        self.cb_link = QComboBox(); self.cb_link.addItems(["Ya", "Tidak"])

        self.cb_promo.setCurrentText("Ya")
        self.cb_diskon.setCurrentText("Tidak")
        self.cb_gratis.setCurrentText("Ya")
        self.cb_link.setCurrentText("Ya")

        form_layout.addRow(QLabel("Promo:"), self.cb_promo)
        form_layout.addRow(QLabel("Diskon:"), self.cb_diskon)
        form_layout.addRow(QLabel("Gratis:"), self.cb_gratis)
        form_layout.addRow(QLabel("Link:"), self.cb_link)
        
        group_input.setLayout(form_layout)
        left_layout.addWidget(group_input)

        self.btn_hitung = QPushButton("Hitung Naive Bayes")
        self.btn_hitung.clicked.connect(self.hitung_naive_bayes)
        left_layout.addWidget(self.btn_hitung)
        
        left_layout.addStretch()

        right_layout = QVBoxLayout()
        group_output = QGroupBox("Hasil Perhitungan & Normalisasi")
        layout_output = QVBoxLayout()
        
        self.output_area = QTextEdit()
        self.output_area.setReadOnly(True)
        layout_output.addWidget(self.output_area)
        
        group_output.setLayout(layout_output)
        right_layout.addWidget(group_output)

        bottom_layout.addLayout(left_layout, 1)
        bottom_layout.addLayout(right_layout, 2)

        main_layout.addLayout(bottom_layout, stretch=2)

    def hitung_naive_bayes(self):
        test_promo = self.cb_promo.currentText()
        test_diskon = self.cb_diskon.currentText()
        test_gratis = self.cb_gratis.currentText()
        test_link = self.cb_link.currentText()

        total_data = len(self.dataset)
        
        count_spam = sum(1 for d in self.dataset if d["Spam"] == "Spam")
        count_tidak = sum(1 for d in self.dataset if d["Spam"] == "Tidak Spam")

        prior_spam = count_spam / total_data
        prior_tidak = count_tidak / total_data

        def get_likelihood(feature, value, target_class):
            count_feature = sum(1 for d in self.dataset if d[feature] == value and d["Spam"] == target_class)
            target_total = count_spam if target_class == "Spam" else count_tidak
            return count_feature / target_total, count_feature, target_total

        like_promo_spam, c1_s, t_s = get_likelihood("Promo", test_promo, "Spam")
        like_diskon_spam, c2_s, _ = get_likelihood("Diskon", test_diskon, "Spam")
        like_gratis_spam, c3_s, _ = get_likelihood("Gratis", test_gratis, "Spam")
        like_link_spam, c4_s, _ = get_likelihood("Link", test_link, "Spam")

        like_promo_tidak, c1_t, t_t = get_likelihood("Promo", test_promo, "Tidak Spam")
        like_diskon_tidak, c2_t, _ = get_likelihood("Diskon", test_diskon, "Tidak Spam")
        like_gratis_tidak, c3_t, _ = get_likelihood("Gratis", test_gratis, "Tidak Spam")
        like_link_tidak, c4_t, _ = get_likelihood("Link", test_link, "Tidak Spam")

        posterior_spam = prior_spam * like_promo_spam * like_diskon_spam * like_gratis_spam * like_link_spam
        posterior_tidak = prior_tidak * like_promo_tidak * like_diskon_tidak * like_gratis_tidak * like_link_tidak

        evidence_p_x = posterior_spam + posterior_tidak
        
        if evidence_p_x > 0:
            persentase_spam = (posterior_spam / evidence_p_x) * 100
            persentase_tidak = (posterior_tidak / evidence_p_x) * 100
        else:
            persentase_spam = 0
            persentase_tidak = 0

        kesimpulan = "Spam" if posterior_spam > posterior_tidak else "Tidak Spam"

        hasil = f"=== HASIL KLASIFIKASI NAIVE BAYES ===\n"
        hasil += f"DATA UJI: Promo={test_promo}, Diskon={test_diskon}, Gratis={test_gratis}, Link={test_link}\n"
        hasil += "="*65 + "\n\n"
        
        hasil += "[1] PROBABILITAS PRIOR ( P(C) )\n"
        hasil += f"    P(Spam)       = {count_spam}/{total_data} = {prior_spam:.2f}\n"
        hasil += f"    P(Tidak Spam) = {count_tidak}/{total_data} = {prior_tidak:.2f}\n\n"

        hasil += "[2] LIKELIHOOD KONDISIONAL ( P(X|C) )\n"
        hasil += "    Kelas = Spam:\n"
        hasil += f"    - P(Promo={test_promo}|Spam)  = {c1_s}/{t_s} = {like_promo_spam:.2f}\n"
        hasil += f"    - P(Diskon={test_diskon}|Spam) = {c2_s}/{t_s} = {like_diskon_spam:.2f}\n"
        hasil += f"    - P(Gratis={test_gratis}|Spam) = {c3_s}/{t_s} = {like_gratis_spam:.2f}\n"
        hasil += f"    - P(Link={test_link}|Spam)   = {c4_s}/{t_s} = {like_link_spam:.2f}\n\n"

        hasil += "    Kelas = Tidak Spam:\n"
        hasil += f"    - P(Promo={test_promo}|Tidak) = {c1_t}/{t_t} = {like_promo_tidak:.2f}\n"
        hasil += f"    - P(Diskon={test_diskon}|Tidak)= {c2_t}/{t_t} = {like_diskon_tidak:.2f}\n"
        hasil += f"    - P(Gratis={test_gratis}|Tidak)= {c3_t}/{t_t} = {like_gratis_tidak:.2f}\n"
        hasil += f"    - P(Link={test_link}|Tidak)  = {c4_t}/{t_t} = {like_link_tidak:.2f}\n\n"

        hasil += "[3] POSTERIOR PROBABILITY ( P(X|C) * P(C) )\n"
        hasil += f"    Nilai Spam       = {posterior_spam:.5f}\n"
        hasil += f"    Nilai Tidak Spam = {posterior_tidak:.5f}\n\n"

        hasil += "[4] NORMALISASI / PERSENTASE ( P(C|X) )\n"
        hasil += f"    P(X) [Evidence]  = {evidence_p_x:.5f}\n"
        hasil += f"    Prob(Spam)       = {persentase_spam:.2f}%\n"
        hasil += f"    Prob(Tidak Spam) = {persentase_tidak:.2f}%\n\n"

        hasil += "[5] KESIMPULAN / ANALISIS HASIL\n"
        hasil += f"    Berdasarkan probabilitas tertinggi ({max(persentase_spam, persentase_tidak):.2f}%),\n"
        hasil += f"    Data uji diklasifikasikan sebagai: >>> {kesimpulan.upper()} <<<\n"

        self.output_area.setText(hasil)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = NaiveBayesApp()
    window.show()
    sys.exit(app.exec_())