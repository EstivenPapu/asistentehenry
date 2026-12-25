from PyQt6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt

STATE_COLORS = {
    "IDLE": "#3b82f6",       # azul
    "LISTENING": "#22c55e",  # verde
    "THINKING": "#eab308",   # amarillo
    "EXECUTING": "#a855f7",  # morado
    "SPEAKING": "#06b6d4",   # cian
    "ERROR": "#ef4444",      # rojo
}

class HenryUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Rex")
        self.resize(280, 320)
        self.setStyleSheet("background-color: #0a0e17;")

        self.circle = QLabel()
        self.circle.setFixedSize(120, 120)
        self._paint_circle("IDLE")

        self.status_label = QLabel("IDLE")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet(
            "color: white; font-size: 18px; font-family: Consolas;"
        )

        layout = QVBoxLayout()
        layout.addStretch()
        layout.addWidget(self.circle, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status_label)
        layout.addStretch()
        self.setLayout(layout)

    def _paint_circle(self, state: str):
        color = STATE_COLORS.get(state, "#3b82f6")
        self.circle.setStyleSheet(f"background-color: {color}; border-radius: 60px;")

    def set_state(self, state: str):
        self._paint_circle(state)
        self.status_label.setText(state)