from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QColor, QPen

class Zbiornik:
    def __init__(self, x, y, width=110, height=150, nazwa=""):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.nazwa = nazwa
        #parametry
        self.pojemnosc = 100.0
        self.aktualna_ilosc = 0.0
        self.poziom = 0.0  #0....1
        #temperatura zbiornika
        self.temp = 20.0
    #gdy cos wplywa do zbiornika
    def dodaj_ciecz(self, ilosc):
        wolne = self.pojemnosc - self.aktualna_ilosc
        dodano = min(ilosc, wolne)
        self.aktualna_ilosc += dodano
        self.aktualizuj_poziom()
        return dodano

    def usun_ciecz(self, ilosc):
        usunieto = min(ilosc, self.aktualna_ilosc)
        #nie mozna odjac wiecej niz jest
        self.aktualna_ilosc -= usunieto
        self.aktualizuj_poziom()
        return usunieto

    def aktualizuj_poziom(self):
        self.poziom = self.aktualna_ilosc / self.pojemnosc

    def czy_pusty(self):
        return self.aktualna_ilosc <= 0.1

    def czy_pelny(self):
        return self.aktualna_ilosc >= self.pojemnosc - 0.1

    #metody od punktów podłączenia rur
    def punkt_gora_srodek(self):
        return (self.x + self.width / 2, self.y)

    def punkt_dol_srodek(self):
        return (self.x + self.width / 2, self.y + self.height)
    #rysowanie zbiornika
    def draw(self, painter: QPainter):
        if self.poziom > 0:
            #wysokosc wody
            h_cieczy = self.height * self.poziom
            #waruenk wymuszajacy zeby woda zaczynala sie od dolu zbiornika
            y_start = self.y + self.height - h_cieczy
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(0, 120, 255, 200))
            #rysowanie wody + kalibracja zeby nie wchodzila na obrys zbiornika
            painter.drawRect(int(self.x + 3), int(y_start), int(self.width - 6), int(h_cieczy - 2))

        #rysowanie zbiornika
        pen = QPen(Qt.white, 4)
        pen.setJoinStyle(Qt.MiterJoin)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawRect(int(self.x), int(self.y), int(self.width), int(self.height))

        #nazwa + temp
        painter.setPen(Qt.white)
        painter.drawText(int(self.x), int(self.y - 10), f"{self.nazwa}  ({self.temp:.1f}C)")
