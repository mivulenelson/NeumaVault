import os
import sys
import requests
from PySide6.QtWidgets import QApplication, QFileDialog, QMessageBox
from app_ui import SecureVaultUI
from crypto_engine import CryptoEngine

SERVER_URL = "http://127.0.0.1:8000"


class VaultController:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.view = SecureVaultUI()
        self.crypto = CryptoEngine("master-key-2026") # in pro use, get this from a login dialog

        # connect buttons
        self.view.up_btn.clicked.connect(self.handle_upload)
        self.view.down_btn.clicked.connect(self.handle_download)

        self.view.refresh_btn.clicked.connect(self.refresh_vault_list)

        self.view.file_list.itemClicked.connect(self.handle_list_click)

    def handle_list_click(self, item):
        self.log(f"Selected for download: {item.text()}")

    def log(self, text):
        self.view.console.append(f"> {text}")

    def handle_upload(self):
        path, _ = QFileDialog.getOpenFileName(self.view, "Select File")
        if not path: return

        try:
            filename = os.path.basename(path)
            self.log(f"Encrypting: {filename}.....")

            with open(path, "rb") as f:
                encrypted_data = self.crypto.encrypt(f.read())

            self.log("Uploading encrypted blob.....")
            files = {'file': (filename + ".enc", encrypted_data)}
            r = requests.post(f"{SERVER_URL}/upload", files=files)

            if r.status_code == 200:
                self.view.progress.setValue(100)
                self.log("SUCCESS: File stored on server.")

        except Exception as e:
            self.log(f"ERROR: {e}")

    def handle_download(self):
        filename, _ = QFileDialog.getOpenFileName(self.view, "Select Encryoted File to Restore", "Encrypted Fiels (*.enc)") 
        if not filename: return

        short_name = os.path.basename(filename)
        try:
            self.log(f"Fetching {short_name} from server....")
            
            r = requests.get(f"{SERVER_URL}/download/{short_name}")

            if r.status_code == 200:
                decrypted_data = self.crypto.decrypt(r.content)
                save_path, _ = QFileDialog.getSaveFileName(self.view, "Save Restored File.")
                with open(save_path, "wb") as f:
                    f.write(decrypted_data)
                self.log("SUCCESS: Integrity verified. File Restored.")
                
        except Exception:
            self.log("SECURITY ALERT: Decrypting failed. File may be corrupted or tampered!")
            QMessageBox.critical(self.view, "Security Breach", "HMAC/Integrity check faied!")

    def refresh_vault_list(self):
        """Fetches the list of encrypted files from the server."""
        try:
            r = requests.get(f"{SERVER_URL}/files")
            if r.status_code == 200:
                files = r.json().get("files", [])
                self.view.file_list.clear() # Assumes a QListWidget named file_list
                for f in files:
                    self.view.file_list.addItem(f)
                self.log(f"Vault Refreshed: {len(files)} files found.")
        except Exception as e:
            self.log(f"Failed to reach server: {e}")

    def start(self):
        self.view.show()
        sys.exit(self.app.exec())

if __name__ == "__main__":
    controller = VaultController()
    controller.start()
