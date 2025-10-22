from PyQt5.QtWidgets import QMainWindow
from PyQt5.uic import loadUi
from PyQt5.QtCore import pyqtSlot

class TelaExemplo(QMainWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        loadUi("view/Exemplo.ui", self)
        self.show()
        self.contador = 0 
        self.btnConfirmar.clicked.connect(self.mostrarInfo)

    def mostrarInfo(self):
        self.contador += 1
        print(f'vc clicou no botao {self.contador}')

        texto = self.inputName.text()
        print(f'nome: {texto}')

        texto = self.campoPassword.text()
        print(f'password: {texto}')

