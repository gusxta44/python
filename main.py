from PyQt5.QtWidgets import QApplication
from view.telaExemplo import TelaExemplo
from PyQt5.QtWidgets import QMainWindow, QApplication
from PyQt5.uic import loadUi

app = QApplication([])
win = QMainWindow()

loadUi("view/Exemplo.ui", win)
win.show()
app.exec_()

if __name__=="__main__":
    app = QApplication([])
    tela = TelaExemplo()
    app.exec_()