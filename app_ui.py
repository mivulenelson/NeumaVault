from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, 
    QPushButton, QTextEdit, QProgressBar, 
    QLabel, QFrame, QListWidget
)
from PySide6.QtCore import Qt


class SecureVaultUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProVault v1.0 | AES-256 Secure Transfer")
        self.resize(500, 600)
        self.setStyleSheet("background: #0f172a; color: #f8fafc;")

        container = QWidget()
        self.setCentralWidget(container)
        layout = QVBoxLayout(container)

        self.status_label = QLabel("SYSTEM STATUS: READY")
        self.status_label.setStyleSheet("color: #22d3ee; font-weight: bold;")
        layout.addWidget(self.status_label)

        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setStyleSheet("background-color: #020617; border: 1px solid #1e293b; font-family: 'Courier New';")
        layout.addWidget(self.console)

        self.progress = QProgressBar()
        self.progress.setStyleSheet("QProgressBar { border: 1px solid #1e293b; text-align: center; } QProgressBar::chunk { background-color: #38bdf8; }")
        layout.addWidget(self.progress)

        self.up_btn = QPushButton("ENCRYPT & UPLOAD")        
        self.down_btn = QPushButton("DOWNLOAD & DECRYPT")

        for b in [self.up_btn, self.down_btn]:
            b.setFixedHeight(50)
            b.setStyleSheet("QPushButton { background-color: #1e293b; border-radius: 4px; font-weight: bold; } QPushButton:hover { background-color: #334155; }")
            layout.addWidget(b)

        self.file_list = QListWidget()
        self.refresh_btn = QPushButton("Refresh Vault")
        
        
        layout.addWidget(QLabel("Remote Encrypted Vault:"))
        layout.addWidget(self.file_list)
        layout.addWidget(self.refresh_btn)
            
