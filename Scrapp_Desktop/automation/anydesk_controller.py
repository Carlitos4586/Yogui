import pyautogui
import subprocess
import time
import threading
import os

class AnyDeskController:
    _instance = None
    _lock = threading.Lock()

    def __init__(self):
        if AnyDeskController._instance is not None:
            raise Exception("Esta clase es un singleton. Usa get_instance().")

    @staticmethod
    def get_instance():
        with AnyDeskController._lock:
            if AnyDeskController._instance is None:
                AnyDeskController._instance = AnyDeskController()
            return AnyDeskController._instance

    def start_anydesk(self):
        try:
            if not self._is_anydesk_running():
                subprocess.Popen(["C:\\Program Files (x86)\\AnyDesk\\AnyDesk.exe"])
                time.sleep(5)
        except FileNotFoundError:
            print("No se pudo encontrar AnyDesk. Verifica la ruta de instalación.")

    def _is_anydesk_running(self):
        return "AnyDesk.exe" in os.popen('tasklist').read()

    def connect_to_remote(self, remote_id, password=None):
        pyautogui.click(400, 300)  # Ajusta según resolución de pantalla
        pyautogui.write(remote_id)
        time.sleep(1)
        pyautogui.press("enter")
        time.sleep(5)

        if password:
            self.enter_password(password)

        self._check_for_errors()

    def enter_password(self, password):
        time.sleep(2)
        pyautogui.write(password)
        pyautogui.press("enter")
        time.sleep(5)

    def _check_for_errors(self):
        # Aquí podrías usar pyautogui.locateOnScreen con imágenes de error
        # Ejemplo: if pyautogui.locateOnScreen("access_denied.png"):
        print("Verificación visual de errores no implementada completamente.")
