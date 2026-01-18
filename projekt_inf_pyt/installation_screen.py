from PyQt5.QtWidgets import QWidget
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPainter

from zbiornik import Zbiornik
from rura import Rura
from devices import Pompa, Grzalka

class InstallationScreen(QWidget):
    def __init__(self):
        super().__init__()
        #background
        self.setStyleSheet("background-color: #222;")
        self.setFixedSize(980, 620)
        #paraemtry zbiornikow
        self.z1 = Zbiornik(60, 60, nazwa="Z1")
        self.z2 = Zbiornik(340, 60, nazwa="Z2")
        self.z3 = Zbiornik(620, 60, nazwa="Z3")
        self.z4 = Zbiornik(340, 320, nazwa="Z4")
        #lista zbiornikow
        self.zbiorniki = [self.z1, self.z2, self.z3, self.z4]
        #obiekty ikonek
        self.pompa = Pompa(x=10, y=110, on=False)
        self.grzalka = Grzalka(x=360, y=520, on=False)

        #wymuszenie zeby rura byla lamana
        def rura_lamana(p_start, p_koniec, mid_y):
            return Rura([p_start, (p_start[0], mid_y), (p_koniec[0], mid_y), p_koniec])
        #punkty startowe gdzie rury podpinaja sie do zbiornikow
        p1 = self.z1.punkt_dol_srodek()
        p2 = self.z2.punkt_gora_srodek()
        p3 = self.z3.punkt_gora_srodek()
        #rozgałęzienie
        self.r12 = rura_lamana(p1, p2, mid_y=220)
        self.r13 = rura_lamana(p1, p3, mid_y=220)

        #podlaczenia do z4
        #wejscia dolem
        p2d = self.z2.punkt_dol_srodek()
        p3d = self.z3.punkt_dol_srodek()
        #wejscie górą
        p4g = self.z4.punkt_gora_srodek()

        self.r24 = rura_lamana(p2d, p4g, mid_y=260)
        self.r34 = rura_lamana(p3d, p4g, mid_y=280)
        #lista rur
        self.rury = [self.r12, self.r13, self.r24, self.r34]

        #timer symulacji
        self.timer = QTimer()
        #jak sie odpali to wlacza sie logika
        self.timer.timeout.connect(self.logika_przeplywu)
        #czy symulacja dziala
        self.running = False

        #parametry symulacji
        #flow - ile wody na tick
        self.flow_speed = 0.8
        #temperatura zadana dla z4
        self.temp_setpoint = 40.0
        #ile łącznie przepompowano
        self.total_pumped = 0.0

        #ustwaienie parametrów startowych
    def apply_start_params(self, params: dict):
        #początkowa ilość cieczy w zbiornikach
        self.z1.aktualna_ilosc = params["z1"]
        self.z2.aktualna_ilosc = params["z2"]
        self.z3.aktualna_ilosc = params["z3"]
        self.z4.aktualna_ilosc = params["z4"]
        #przeliczenie poziomu
        #bazowa temperatura
        for z in self.zbiorniki:
            z.aktualizuj_poziom()
            z.temp = 20.0

        self.flow_speed = params["flow"]
        self.temp_setpoint = params["setpoint"]
        self.total_pumped = 0.0
        self.update()

    #start/stop symulacji
    def start_stop(self):
        if self.running:
            self.timer.stop()
        else:
            self.timer.start(30)
        self.running = not self.running
    #przełącznie pompy
    def toggle_pump(self):
        self.pompa.on = not self.pompa.on
        self.update()

    # przełącznie grzałki
    def toggle_heater(self):
        self.grzalka.on = not self.grzalka.on
        self.update()

    def logika_przeplywu(self):
        #reset rur na nie płynie
        for r in self.rury:
            r.ustaw_przeplyw(False)
        #chłodzenie
        for z in self.zbiorniki:
            z.temp += (20.0 - z.temp) * 0.01
        #jesli grzalka właczona podgrzewa
        if self.grzalka.on:
            self.z4.temp += 0.08
        #pompa off =koniec
        if not self.pompa.on:
            self.update()
            return

        #przepływ
        # Z1 -> Z2 i Z1 -> Z3
        plynie_12 = plynie_13 = False
        #warunki logiczne
        if (not self.z1.czy_pusty()) and (not self.z2.czy_pelny()):
            il = self.z1.usun_ciecz(self.flow_speed * 0.5)
            dod = self.z2.dodaj_ciecz(il)
            self.total_pumped += dod
            plynie_12 = dod > 0

        if (not self.z1.czy_pusty()) and (not self.z3.czy_pelny()):
            il = self.z1.usun_ciecz(self.flow_speed * 0.5)
            dod = self.z3.dodaj_ciecz(il)
            self.total_pumped += dod
            plynie_13 = dod > 0

        #rysowac jesli ciecz w srodku
        self.r12.ustaw_przeplyw(plynie_12)
        self.r13.ustaw_przeplyw(plynie_13)

        # Z2 -> Z4
        plynie_24 = False
        if self.z2.aktualna_ilosc > 5.0 and (not self.z4.czy_pelny()):
            il = self.z2.usun_ciecz(self.flow_speed * 0.8)
            dod = self.z4.dodaj_ciecz(il)
            self.total_pumped += dod
            plynie_24 = dod > 0
        self.r24.ustaw_przeplyw(plynie_24)

        # Z3 -> Z4
        plynie_34 = False
        if self.z3.aktualna_ilosc > 5.0 and (not self.z4.czy_pelny()):
            il = self.z3.usun_ciecz(self.flow_speed * 0.8)
            dod = self.z4.dodaj_ciecz(il)
            self.total_pumped += dod
            plynie_34 = dod > 0
        self.r34.ustaw_przeplyw(plynie_34)

        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        #pierw rury potem zbiorniki
        for r in self.rury:
            r.draw(p)
        for z in self.zbiorniki:
            z.draw(p)

        self.pompa.draw(p)
        self.grzalka.draw(p)

        #status
        p.setPen(Qt.white)
        p.drawText(20, 20, f"Flow: {self.flow_speed:.2f}   Setpoint Z4: {self.temp_setpoint:.1f}C   Przepompowano: {self.total_pumped:.1f}")
