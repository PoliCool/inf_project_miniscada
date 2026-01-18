from dataclasses import dataclass
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPainter, QColor, QPen
#automatyczny konstruktor
@dataclass
class Pompa:
    #pozycja pompy
    x: int
    y: int
    #czy pompa włączona
    on: bool = False
    #rysowanie pompy
    def draw(self, painter: QPainter):
        #kontur
        painter.setPen(QPen(Qt.white, 2))
        #wypełnienie
        painter.setBrush(QColor(80, 80, 80))
        #
        painter.drawEllipse(self.x, self.y, 40, 40)
        painter.setPen(Qt.white)
        #podpis
        painter.drawText(self.x, self.y + 55, "POMPA")
        painter.setPen(Qt.NoPen)
        #lampka
        #true = zielony, false = czerwony
        painter.setBrush(QColor(0, 200, 0, 200) if self.on else QColor(200, 0, 0, 200))
        painter.drawEllipse(self.x + 12, self.y + 12, 16, 16)

@dataclass
#analogicznie co pompa
class Grzalka:
    x: int
    y: int
    on: bool = False

    def draw(self, painter: QPainter):
        painter.setPen(QPen(Qt.white, 2))
        painter.setBrush(QColor(80, 80, 80))
        #prostokat
        painter.drawRect(self.x, self.y, 50, 25)
        painter.setPen(Qt.white)
        painter.drawText(self.x, self.y + 45, "GRZAŁKA")
        painter.setPen(Qt.NoPen)
        #stan wł/wył
        painter.setBrush(QColor(255, 180, 0, 220) if self.on else QColor(80, 80, 80, 220))
        painter.drawRect(self.x + 4, self.y + 4, 42, 17)
