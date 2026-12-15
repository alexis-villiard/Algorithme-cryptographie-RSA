import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel,
    QPushButton, QTextEdit, QLineEdit)
from PyQt5.QtCore import Qt
import math_applique 

# création de la page principale.
class Dashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("RSA Dashboard")
        self.setFixedSize(500, 600)

        self.cle_publique = None
        self.cle_privee= None
        self.ciphertext = None

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignTop)

        self.input_edit = QLineEdit()
        self.input_edit.setPlaceholderText("Message RSA")
        layout.addWidget(self.input_edit)

        self.key_btn = QPushButton("Générer les clés publiques et privées")
        self.key_btn.clicked.connect(self.generer_cles)
        layout.addWidget(self.key_btn)

        self.encrypt_btn = QPushButton("Crypte le message")
        self.encrypt_btn.clicked.connect(self.crypte_message)
        layout.addWidget(self.encrypt_btn)

        self.decrypt_btn = QPushButton("Décrypte le message")
        self.decrypt_btn.clicked.connect(self.decrypte_message)
        layout.addWidget(self.decrypt_btn)

        self.keys_output = QTextEdit()
        self.keys_output.setReadOnly(True)
        layout.addWidget(self.keys_output)

        self.cipher_output = QTextEdit()
        self.cipher_output.setReadOnly(True)
        layout.addWidget(self.cipher_output)

        self.decrypt_output = QTextEdit()
        self.decrypt_output.setReadOnly(True)
        layout.addWidget(self.decrypt_output)

        self.setLayout(layout)

    def generer_cles(self):
        self.public_key, self.private_key = math_applique.generer_cle()
        self.keys_output.setText(
            f"Clé publique: {self.public_key}\n Clé privée: {self.private_key}"
        )

    def crypte_message(self):
        if not self.public_key:
            self.cipher_output.setText("Générer la clé en premier svp")
            return

        msg = self.input_edit.text()
        self.ciphertext = math_applique.message_crypte(msg, self.public_key)
        self.cipher_output.setText(f"Ciphertext:\n{self.ciphertext}")

    def decrypte_message(self):
        if not self.private_key or not self.ciphertext:
            self.decrypt_output.setText("Crypte quelque chose en premier svp")
            return

        plaintext = math_applique.message_decrypte(self.ciphertext, self.private_key)
        self.decrypt_output.setText(f"Décrypter:\n{plaintext}")

app = QApplication(sys.argv)
window = Dashboard()
window.show()
sys.exit(app.exec_())

