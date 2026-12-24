"""Compact application navigation."""

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFrame, QLabel, QPushButton, QVBoxLayout, QWidget

from ui.theme import COLORS


class Sidebar(QWidget):
    navigate = Signal(str)

    ITEMS = [
        ("OVERVIEW", [("D", "Dashboard", "dashboard")]),
        ("MONITOR", [("P", "Processes", "processes"), ("F", "Search", "search")]),
        ("SYSTEM", [("S", "Storage", "storage"), ("U", "Startup", "startup")]),
        ("", [("A", "Activity", "activity"), ("C", "Settings", "settings")]),
    ]

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setFixedWidth(232)
        self.setObjectName("sidebar")
        self.setStyleSheet(
            f"QWidget#sidebar {{ background: {COLORS['surface']}; "
            f"border-right: 1px solid {COLORS['border']}; }}"
        )
        root = QVBoxLayout(self)
        root.setContentsMargins(14, 18, 14, 16)
        root.setSpacing(5)

        brand = QFrame()
        brand.setObjectName("brand")
        brand.setStyleSheet("QFrame#brand { background: transparent; border: 0; }")
        brand_layout = QVBoxLayout(brand)
        brand_layout.setContentsMargins(9, 2, 8, 18)
        brand_layout.setSpacing(9)
        mark = QLabel("P")
        mark.setFixedSize(37, 37)
        mark.setAlignment(Qt.AlignmentFlag.AlignCenter)
        mark.setStyleSheet(
            f"background: {COLORS['accent_soft']}; color: {COLORS['accent']}; "
            "border-radius: 11px; font-size: 19pt; font-weight: 700;"
        )
        name = QLabel("ProcXFind")
        name.setStyleSheet("font-size: 15pt; font-weight: 700;")
        caption = QLabel("SYSTEM INTELLIGENCE")
        caption.setStyleSheet(
            f"color: {COLORS['muted']}; font-size: 7pt; letter-spacing: 1.2px;"
        )
        brand_layout.addWidget(mark)
        brand_layout.addSpacing(4)
        brand_layout.addWidget(name)
        brand_layout.addWidget(caption)
        root.addWidget(brand)

        self.buttons: dict[str, QPushButton] = {}
        for section, items in self.ITEMS:
            if section:
                label = QLabel(section)
                label.setStyleSheet(
                    f"color: {COLORS['subtle']}; font-size: 8pt; font-weight: 700; "
                    "letter-spacing: 1px; padding: 12px 9px 5px;"
                )
                root.addWidget(label)
            for icon, title, page_id in items:
                button = QPushButton(f"  {icon}     {title}")
                button.setCursor(Qt.CursorShape.PointingHandCursor)
                button.setMinimumHeight(39)
                button.setStyleSheet(self._button_style(False))
                button.clicked.connect(lambda checked=False, target=page_id: self.navigate.emit(target))
                self.buttons[page_id] = button
                root.addWidget(button)
        root.addStretch()

        status = QFrame()
        status.setObjectName("session_status")
        status.setStyleSheet(
            f"QFrame#session_status {{ background: {COLORS['surface_raised']}; "
            f"border: 1px solid {COLORS['border']}; border-radius: 10px; }}"
        )
        status_layout = QVBoxLayout(status)
        status_layout.setContentsMargins(12, 11, 12, 11)
        status_layout.setSpacing(4)
        status_title = QLabel("LOCAL SESSION")
        status_title.setStyleSheet(
            f"color: {COLORS['muted']}; font-size: 8pt; font-weight: 700; letter-spacing: .7px;"
        )
        status_text = QLabel("●  Running on this device")
        status_text.setStyleSheet(f"color: {COLORS['green']}; font-size: 9pt;")
        status_layout.addWidget(status_title)
        status_layout.addWidget(status_text)
        root.addWidget(status)

    @staticmethod
    def _button_style(active: bool) -> str:
        background = COLORS["accent_soft"] if active else "transparent"
        foreground = COLORS["accent"] if active else COLORS["muted"]
        return (
            f"QPushButton {{ text-align: left; color: {foreground}; background: {background}; "
            "border: 0; border-radius: 8px; padding: 7px 10px; font-weight: 600; }"
            f"QPushButton:hover {{ color: {COLORS['text']}; background: {COLORS['surface_hover']}; }}"
        )

    def set_active(self, page_id: str) -> None:
        for key, button in self.buttons.items():
            button.setStyleSheet(self._button_style(key == page_id))