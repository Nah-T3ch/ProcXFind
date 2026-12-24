"""Lightweight context strip shown above the active page."""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QWidget

from ui.theme import COLORS


class TitleBar(QWidget):
    website_requested = Signal()

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("topbar")
        self.setFixedHeight(54)
        self.setStyleSheet(
            f"QWidget#topbar {{ background: {COLORS['bg']}; "
            f"border-bottom: 1px solid {COLORS['border']}; }}"
        )
        layout = QHBoxLayout(self)
        layout.setContentsMargins(27, 0, 28, 0)
        self.context = QLabel("DEVICE OVERVIEW")
        self.context.setStyleSheet(
            f"color: {COLORS['muted']}; font-size: 8pt; font-weight: 700; letter-spacing: 1px;"
        )
        self.status = QLabel("Connecting to local system…")
        self.status.setStyleSheet(f"color: {COLORS['muted']}; font-size: 9pt;")
        self.website_button = QPushButton("Website version")
        self.website_button.setToolTip("Open the local browser dashboard")
        self.website_button.setStyleSheet(
            f"QPushButton {{ color: {COLORS['text']}; background: {COLORS['surface_raised']}; "
            f"border: 1px solid {COLORS['border']}; border-radius: 7px; padding: 7px 11px; }}"
            f"QPushButton:hover {{ background: {COLORS['surface_hover']}; }}"
        )
        self.website_button.clicked.connect(self.website_requested.emit)
        layout.addWidget(self.context)
        layout.addStretch()
        layout.addWidget(self.status)
        layout.addWidget(self.website_button)

    def set_status(self, text: str) -> None:
        self.status.setText(text)

    def set_context(self, text: str) -> None:
        self.context.setText(text.upper())