from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QTextEdit,
    QLineEdit, QPushButton, QLabel
)
from PySide6.QtCore import Qt

from core.ai_engine import ask_orion
from core.text_to_speech import speak
from utils.logger import log

class OrionUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ORION AI")
        self.setFixedSize(600, 700)

        self.layout = QVBoxLayout()

        self.status = QLabel("● ORION STANDBY")
        self.status.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.status)

        self.chat = QTextEdit()
        self.chat.setReadOnly(True)
        self.layout.addWidget(self.chat)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Type command for ORION...")
        self.layout.addWidget(self.input)

        self.send_btn = QPushButton("SEND")
        self.send_btn.clicked.connect(self.process_text)
        self.layout.addWidget(self.send_btn)

        self.setLayout(self.layout)
        self.load_styles()

    def load_styles(self):
        with open("ui/styles.qss", "r") as f:
            self.setStyleSheet(f.read())

    def process_text(self):
        user_text = self.input.text()
        if not user_text:
            return

        self.chat.append(f"You: {user_text}")
        self.input.clear()

        log("Processing input...")
        reply = ask_orion(user_text)

        self.chat.append(f"ORION: {reply}")
        speak(reply)
