import sys
from datetime import datetime
import pytz
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QComboBox
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QFontDatabase


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel("00:00:00", self)
        self.date_label = QLabel("", self)  # Novo Label para a Data

        self.cities = {
            "Brasília (Brasil)": "America/Sao_Paulo",
            "Nova York (EUA)": "America/New_York",
            "Londres (Reino Unido)": "Europe/London",
            "Tóquio (Japão)": "Asia/Tokyo",
            "Paris (França)": "Europe/Paris",
            "Dubai (EAU)": "Asia/Dubai"
        }
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Relógio Mundial Pro")
        self.setGeometry(600, 400, 450, 250)
        self.setStyleSheet("background-color: #121212;")  # Fundo Grafite Escuro

        vbox = QVBoxLayout()

        # Menu de Cidades
        self.city_selector = QComboBox()
        self.city_selector.addItems(self.cities.keys())
        self.city_selector.setStyleSheet(
            """
            QComboBox {
                color: white; 
                background-color: #333; 
                font-size: 16px; 
                border-radius: 5px;
                padding: 5px;
            }
        """)
        vbox.addWidget(self.city_selector)

        # Estilização do Relógio
        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("color: #00FF00; font-size: 80px;")  # Verde Neon

        # Estilização da Data
        self.date_label.setAlignment(Qt.AlignCenter)
        self.date_label.setStyleSheet("color: #AAAAAA; font-size: 20px; margin-bottom: 10px;")

        # Carregar Fonte Digital
        font_id = QFontDatabase.addApplicationFont("relogiodigital/DS-DIGIT.TTF")
        if font_id != -1:
            font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
            self.time_label.setFont(QFont(font_family, 100))

        vbox.addWidget(self.time_label)
        vbox.addWidget(self.date_label)  # Adiciona a data no layout
        self.setLayout(vbox)

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.update_time()

    def update_time(self):
        # Localiza o fuso horário baseado na seleção
        selected_city = self.city_selector.currentText()
        timezone_str = self.cities[selected_city]
        timezone = pytz.timezone(timezone_str)

        # Obtém o momento exato naquela região
        now = datetime.now(timezone)

        # Formata Hora e Data
        time_string = now.strftime("%H:%M:%S")
        date_string = now.strftime("%A, %d de %B de %Y")  # Ex: Monday, 25 de May...

        # Tradução simples de dias/meses (opcional, aqui está em inglês por padrão do sistema)
        self.time_label.setText(time_string)
        self.date_label.setText(date_string)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())