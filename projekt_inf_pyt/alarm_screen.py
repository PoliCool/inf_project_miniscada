from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget

class AlarmScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("background-color: #222; color: white;")
        #layout
        layout = QVBoxLayout()
        self.setLayout(layout)

        self.label = QLabel("Alarmy / Raport")
        self.label.setStyleSheet("font-size: 18px;")
        layout.addWidget(self.label)

        self.list = QListWidget()
        #lista na alarmy
        self.list.setStyleSheet("background-color: #111; color: white;")
        layout.addWidget(self.list)

        self.small = QLabel("")
        layout.addWidget(self.small)

    def update_alarms(self, screen):
        self.list.clear()
        #logika
        for z in screen.zbiorniki:
            if z.poziom > 0.90:
                self.list.addItem(f"[ALARM] {z.nazwa}: poziom > 90%")
            if z.poziom < 0.10:
                #warn nie alarm
                self.list.addItem(f"[WARN]  {z.nazwa}: poziom < 10%")

        if screen.z4.temp > screen.temp_setpoint + 5.0:
            self.list.addItem(f"[ALARM] Z4: temp {screen.z4.temp:.1f}C > setpoint+5")

        self.small.setText(
            f"Pompa: {'ON' if screen.pompa.on else 'OFF'} | "
            f"Grzałka: {'ON' if screen.grzalka.on else 'OFF'} | "
            f"Przepompowano: {screen.total_pumped:.1f}"
        )
