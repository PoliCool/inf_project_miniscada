from PyQt5.QtWidgets import QWidget, QPushButton, QVBoxLayout, QHBoxLayout, QStackedWidget, QMessageBox
from PyQt5.QtCore import QTimer

from installation_screen import InstallationScreen
from alarm_screen import AlarmScreen
from start_dialog import StartDialog

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        #ustwaienia okna
        self.setWindowTitle("projekt")
        self.setFixedSize(1000, 700)
        self.setStyleSheet("background-color: #123;")
        #ekrany
        self.installation = InstallationScreen()
        self.alarms = AlarmScreen()
        #przełączanie ekranów
        self.stack = QStackedWidget()
        self.stack.addWidget(self.installation)  # 0
        self.stack.addWidget(self.alarms)        # 1
        #przyciski
        btn_row = QHBoxLayout()
        self.btn_install = QPushButton("Instalacja")
        self.btn_alarms = QPushButton("Alarmy/Raport")
        self.btn_start = QPushButton("Start/Stop")
        self.btn_pump = QPushButton("Pompa ON/OFF")
        self.btn_heater = QPushButton("Grzalka ON/OFF")
        self.btn_params = QPushButton("Ustaw parametry")
        #styl przyciskow
        for b in (self.btn_install, self.btn_alarms, self.btn_start, self.btn_pump, self.btn_heater, self.btn_params):
            b.setStyleSheet("background-color: #444; color: white; padding: 6px;")

        #layout przycisków
        btn_row.addWidget(self.btn_install)
        btn_row.addWidget(self.btn_alarms)
        btn_row.addStretch(1)
        btn_row.addWidget(self.btn_params)
        btn_row.addWidget(self.btn_pump)
        btn_row.addWidget(self.btn_heater)
        btn_row.addWidget(self.btn_start)
        #layout stack->przyuciski
        main = QVBoxLayout()
        main.addWidget(self.stack)
        main.addLayout(btn_row)
        self.setLayout(main)
        #Sygnały/akcje
        self.btn_install.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        self.btn_alarms.clicked.connect(self.open_alarms)
        #sterowanie
        self.btn_start.clicked.connect(self.installation.start_stop)
        self.btn_pump.clicked.connect(self.installation.toggle_pump)
        self.btn_heater.clicked.connect(self.installation.toggle_heater)
        self.btn_params.clicked.connect(self.ask_params)
        #trzeba podać parametry
        self.ask_params(first=True)
        #sprawdzenie alarmów co 300ms
        self.alarm_timer = QTimer()
        self.alarm_timer.timeout.connect(self.refresh_alarms)
        self.alarm_timer.start(300)

    def ask_params(self, first=False):
        d = StartDialog()
        if d.exec_() == d.Accepted:
            self.installation.apply_start_params(d.values())
        else:
            if first:
                QMessageBox.information(self, "warning", "brak parametrów startowych.")
                self.close()
    #przełączenie ekrtanów
    def open_alarms(self):
        self.stack.setCurrentIndex(1)
        self.refresh_alarms()
    #stan procesu, alarmy go odczytują
    def refresh_alarms(self):
        if self.stack.currentIndex() == 1:
            self.alarms.update_alarms(self.installation)
