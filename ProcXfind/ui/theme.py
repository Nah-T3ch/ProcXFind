"""Shared design tokens and application-wide Qt styling."""

import os

from PySide6.QtGui import QFont, QFontDatabase
from PySide6.QtWidgets import QApplication


COLORS = {
    "bg": "#0b0e14",
    "surface": "#11151e",
    "surface_raised": "#171c27",
    "surface_hover": "#1c2330",
    "border": "#242b38",
    "text": "#edf1f7",
    "muted": "#858fa2",
    "subtle": "#596477",
    "accent": "#7c8cff",
    "accent_soft": "#242b4a",
    "green": "#5ed6a0",
    "amber": "#f2bd62",
    "red": "#ff7888",
}


def apply_theme(app: QApplication) -> None:
    font_path = os.path.join(
        os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "segoeui.ttf"
    )
    family = "sans-serif"
    if os.path.isfile(font_path):
        font_id = QFontDatabase.addApplicationFont(font_path)
        if font_id >= 0:
            family = "Segoe UI"
    app.setFont(QFont(family, 10))
    app.setStyleSheet(
        f"""
        * {{ color: {COLORS['text']}; }}
        QMainWindow, QWidget#root {{ background: {COLORS['bg']}; }}
        QWidget {{ font-family: "{family}"; font-size: 10pt; }}
        QLabel {{ background: transparent; }}
        QLineEdit, QComboBox {{
            background: {COLORS['surface_raised']};
            border: 1px solid {COLORS['border']};
            border-radius: 8px;
            padding: 9px 12px;
            selection-background-color: {COLORS['accent']};
        }}
        QLineEdit:focus, QComboBox:focus {{ border-color: {COLORS['accent']}; }}
        QLineEdit::placeholder {{ color: {COLORS['subtle']}; }}
        QPushButton {{
            background: {COLORS['surface_raised']};
            border: 1px solid {COLORS['border']};
            border-radius: 8px;
            padding: 8px 13px;
        }}
        QPushButton:hover {{ background: {COLORS['surface_hover']}; border-color: #343e50; }}
        QPushButton:pressed {{ background: {COLORS['accent_soft']}; }}
        QTableWidget {{
            background: {COLORS['surface']};
            alternate-background-color: #131823;
            border: 0;
            gridline-color: transparent;
            selection-background-color: {COLORS['accent_soft']};
            selection-color: {COLORS['text']};
        }}
        QHeaderView::section {{
            background: {COLORS['surface']};
            color: {COLORS['muted']};
            border: 0;
            border-bottom: 1px solid {COLORS['border']};
            padding: 11px 10px;
            font-size: 9pt;
            font-weight: 600;
        }}
        QTableWidget::item {{ padding: 8px 10px; border: 0; }}
        QScrollBar:vertical {{ background: transparent; width: 9px; margin: 2px; }}
        QScrollBar::handle:vertical {{ background: #30394a; min-height: 28px; border-radius: 4px; }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}
        QToolTip {{
            background: {COLORS['surface_raised']};
            color: {COLORS['text']};
            border: 1px solid {COLORS['border']};
            padding: 5px 8px;
        }}
        """
    )