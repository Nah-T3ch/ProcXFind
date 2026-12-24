"""Small, explicit application settings page."""

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

from ui.components import PageHeading, Panel, make_panel_layout
from ui.theme import COLORS


class SettingsPage(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        root = QVBoxLayout(self)
        root.setContentsMargins(30, 27, 30, 26)
        root.setSpacing(20)
        root.addWidget(PageHeading("Settings", "About this local system utility."))
        panel = Panel()
        layout = make_panel_layout(panel)
        for title, detail in (
            ("Appearance", "ProcXFind uses a high-contrast dark interface."),
            ("Refresh interval", "The live system snapshot updates every 5 seconds."),
            ("Privacy", "Process details are read locally and are not uploaded."),
            ("Version", "ProcXFind · Initial desktop UI"),
        ):
            heading = QLabel(title)
            heading.setStyleSheet("font-weight: 650;")
            description = QLabel(detail)
            description.setStyleSheet(f"color: {COLORS['muted']};")
            layout.addWidget(heading)
            layout.addWidget(description)
        root.addWidget(panel)
        root.addStretch()