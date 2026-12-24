"""Startup items page with a clear indication when system integration is absent."""

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

from ui.components import PageHeading, Panel, make_panel_layout
from ui.theme import COLORS


class StartupPage(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        root = QVBoxLayout(self)
        root.setContentsMargins(30, 27, 30, 26)
        root.setSpacing(20)
        root.addWidget(PageHeading("Startup", "Understand what launches when you sign in."))
        panel = Panel()
        layout = make_panel_layout(panel)
        title = QLabel("Startup integration isn’t connected yet")
        title.setStyleSheet("font-size: 13pt; font-weight: 650;")
        message = QLabel(
            "This starter build does not read or change Windows startup entries. "
            "No startup items are being hidden or modified."
        )
        message.setWordWrap(True)
        message.setStyleSheet(f"color: {COLORS['muted']}; line-height: 1.5;")
        layout.addWidget(title)
        layout.addWidget(message)
        root.addWidget(panel)
        root.addStretch()