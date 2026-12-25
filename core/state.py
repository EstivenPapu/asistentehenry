from PyQt6.QtCore import QObject, pyqtSignal

class StateSignal(QObject):
    changed = pyqtSignal(str)

# Instancia única compartida por todo el proyecto
state_signal = StateSignal()