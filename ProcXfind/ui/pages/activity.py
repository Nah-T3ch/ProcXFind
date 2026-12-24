"""In-session activity feed."""

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

from ui.components import PageHeading, Panel, make_panel_layout
from ui.theme import COLORS


class ActivityPage(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.events: list[str] = []
        root = QVBoxLayout(self)
        root.setContentsMargins(30, 27, 30, 26)
        root.setSpacing(20)
        root.addWidget(PageHeading("Activity", "A private, in-session timeline of this app’s actions."))
        self.panel = Panel()
        self.panel_layout = make_panel_layout(self.panel)
        root.addWidget(self.panel)
        root.addStretch()
        self._render()

    def add_event(self, message: str) -> None:
        self.events.insert(0, message)
        self.events = self.events[:30]
        self._render()

    def _render(self) -> None:
        while self.panel_layout.count():
            item = self.panel_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
        if not self.events:
            empty = QLabel("Your refresh and navigation activity will appear here.")
            empty.setStyleSheet(f"color: {COLORS['muted']}; padding: 12px 0;")
            self.panel_layout.addWidget(empty)
            return
        for event in self.events:
            row = QLabel(f"  ◦   {event}")
            row.setStyleSheet(f"padding: 10px 2px; color: {COLORS['text']};")
            self.panel_layout.addWidget(row)