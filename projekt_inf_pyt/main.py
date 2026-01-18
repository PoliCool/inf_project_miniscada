import sys
from PyQt5.QtWidgets import QApplication
from main_window import MainWindow

def main():
    #stworzenie aplikacji
    app = QApplication(sys.argv)
    #okno
    w = MainWindow()
    #wyświtlenie okna
    w.show()
    #pętla
    sys.exit(app.exec_())

#warunek dla testó
if __name__ == "__main__":
    main()
