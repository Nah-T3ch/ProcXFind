"""Small reusable widgets that keep pages visually consistent."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from ui.theme import COLORS


class Panel(QFrame):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("panel")
        self.setStyleSheet(
            f"QFrame#panel {{ background: {COLORS['surface']}; "
            f"border: 1px solid {COLORS['border']}; border-radius: 12px; }}"
        )


class PageHeading(QWidget):
    def __init__(
        self,
        title: str,
        subtitle: str,
        action: QWidget | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 5)
        copy = QVBoxLayout()
        copy.setSpacing(4)
        heading = QLabel(title)
        heading.setStyleSheet("font-size: 23pt; font-weight: 700;")
        description = QLabel(subtitle)
        description.setStyleSheet(f"color: {COLORS['muted']}; font-size: 10pt;")
        copy.addWidget(heading)
        copy.addWidget(description)
        layout.addLayout(copy)
        layout.addStretch()
        if action:
            layout.addWidget(action, 0, Qt.AlignmentFlag.AlignBottom)


class MetricCard(Panel):
    def __init__(
        self,
        label: str,
        value: str = "—",
        detail: str = "",
        accent: str | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(17, 15, 17, 15)
        layout.setSpacing(7)
        self.label = QLabel(label.upper())
        self.label.setStyleSheet(
            f"color: {COLORS['muted']}; font-size: 8pt; font-weight: 700; letter-spacing: 1px;"
        )
        self.value = QLabel(value)
        self.value.setStyleSheet(
            f"font-size: 25pt; font-weight: 700; color: {accent or COLORS['text']};"
        )
        self.detail = QLabel(detail)
        self.detail.setStyleSheet(f"color: {COLORS['muted']}; font-size: 9pt;")
        layout.addWidget(self.label)
        layout.addWidget(self.value)
        layout.addWidget(self.detail)

    def set_value(self, value: str, detail: str | None = None) -> None:
        self.value.setText(value)
        if detail is not None:
            self.detail.setText(detail)


class SearchField(QLineEdit):
    def __init__(self, placeholder: str = "Search processes…", parent: QWidget | None = None):
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        self.setClearButtonEnabled(True)
        self.setMinimumHeight(40)


class SectionHeading(QWidget):
    def __init__(self, title: str, trailing: str = "", parent: QWidget | None = None):
        super().__init__(parent)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self.title_label = QLabel(title)
        self.title_label.setStyleSheet("font-size: 11pt; font-weight: 650;")
        layout.addWidget(self.title_label)
        layout.addStretch()
        if trailing:
            note = QLabel(trailing)
            note.setStyleSheet(f"color: {COLORS['muted']}; font-size: 9pt;")
            layout.addWidget(note)


def make_panel_layout(panel: Panel, margins: tuple[int, int, int, int] = (17, 15, 17, 16)) -> QVBoxLayout:
    layout = QVBoxLayout(panel)
    layout.setContentsMargins(*margins)
    layout.setSpacing(12)
    return layout


def make_action_button(text: str, primary: bool = False) -> QPushButton:
    button = QPushButton(text)
    if primary:
        button.setStyleSheet(
            f"QPushButton {{ background: {COLORS['accent']}; color: #0b0e14; "
            "border: 0; border-radius: 8px; padding: 9px 15px; font-weight: 700; }"
            f"QPushButton:hover {{ background: #94a0ff; }}"
        )
    return button


def make_table(headers: list[str]):
    from PySide6.QtWidgets import QHeaderView, QTableWidget

    table = QTableWidget(0, len(headers))
    table.setHorizontalHeaderLabels(headers)
    table.setAlternatingRowColors(True)
    table.setShowGrid(False)
    table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
    table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
    table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
    table.verticalHeader().setVisible(False)
    table.verticalHeader().setDefaultSectionSize(42)
    table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
    table.horizontalHeader().setHighlightSections(False)
    return table