from PyQt5.QtCore import Qt, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath

class Rura:
    #punkty -> x1,y1 itp
    def __init__(self, punkty, grubosc=12, kolor=Qt.gray):

        self.punkty = [QPointF(float(p[0]), float(p[1])) for p in punkty]
        self.grubosc = grubosc
        self.kolor_rury = kolor
        self.kolor_cieczy = QColor(0, 180, 255)
        self.czy_plynie = False
    #tylko informacja o tym czy plynie czy nie
    def ustaw_przeplyw(self, plynie: bool):
        self.czy_plynie = plynie
    #rysowanie rury
    def draw(self, painter: QPainter):
        #rura musi miec co najmniej 2 pkt
        if len(self.punkty) < 2:
            return
        #trasa
        path = QPainterPath()
        #tablica punktów
        path.moveTo(self.punkty[0])
        for p in self.punkty[1:]:
            path.lineTo(p)
        #parametry obudowy rury
        pen_rura = QPen(self.kolor_rury, self.grubosc, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
        painter.setPen(pen_rura)
        painter.setBrush(Qt.NoBrush)
        painter.drawPath(path)
        #jesli ciecz plynie to rysujemy
        if self.czy_plynie:
            pen_ciecz = QPen(self.kolor_cieczy, self.grubosc - 4, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
            painter.setPen(pen_ciecz)
            painter.drawPath(path)
