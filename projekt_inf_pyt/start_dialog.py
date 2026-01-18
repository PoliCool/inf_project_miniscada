from PyQt5.QtWidgets import QDialog, QFormLayout, QDoubleSpinBox, QDialogButtonBox

class StartDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Start - parametry")
        self.setModal(True)

        layout = QFormLayout()
        self.setLayout(layout)

        #pola dla zbiorników
        self.z1 = QDoubleSpinBox(); self.z2 = QDoubleSpinBox()
        self.z3 = QDoubleSpinBox(); self.z4 = QDoubleSpinBox()
        #pętla dla zbiornikow
        for sp in (self.z1, self.z2, self.z3, self.z4):
            sp.setRange(0, 100)
            sp.setDecimals(1)
            sp.setSingleStep(5.0)

        #wartosci startowe
        self.z1.setValue(100.0)
        self.z2.setValue(0.0)
        self.z3.setValue(0.0)
        self.z4.setValue(0.0)

        #szybkosc przeplywu
        self.flow = QDoubleSpinBox()
        #nie moze byc 0 bo nic by nie plynelo
        self.flow.setRange(0.1, 10.0)
        self.flow.setValue(0.8)
        self.flow.setSingleStep(0.1)

        self.setpoint = QDoubleSpinBox()
        self.setpoint.setRange(10.0, 100.0)
        self.setpoint.setValue(40.0)
        self.setpoint.setSingleStep(1.0)

        #dodanie pól
        layout.addRow("Poziom start Z1 (0-100):", self.z1)
        layout.addRow("Poziom start Z2 (0-100):", self.z2)
        layout.addRow("Poziom start Z3 (0-100):", self.z3)
        layout.addRow("Poziom start Z4 (0-100):", self.z4)
        layout.addRow("Szybkosc przeplywu:", self.flow)
        layout.addRow("Setpoint temp (Z4):", self.setpoint)

        #przyciski ok/canccel
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addRow(buttons)
    #pobieranie wartości
    def values(self):
        return {
            "z1": float(self.z1.value()),
            "z2": float(self.z2.value()),
            "z3": float(self.z3.value()),
            "z4": float(self.z4.value()),
            "flow": float(self.flow.value()),
            "setpoint": float(self.setpoint.value()),
        }
