from PyQt5.QtWidgets import QApplication
from view.telaExemplo import TelaExemplo

if __name__=="__main__":
    app = QApplication([])
    tela = TelaExemplo()
    app.exec_()